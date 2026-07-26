#!/usr/bin/env python3
# ==============================================================================#
#  build_requirements_manifest.py
#
#  Deterministic dependency-manifest synthesiser for the reference implementation
#  of Toledo, Dimotta Bré & Montes-Rojas (2026), arXiv:2607.15385.
#
#  DESIGN CONSTRAINT (non-negotiable): this module imports ONLY the Python
#  standard library. A manifest generator that depends on the packages it is
#  meant to pin cannot be executed on a clean interpreter and is therefore
#  useless as a bootstrap artifact. Do not add third-party imports here.
#
#  Author  : CS Chirinda
#  License : MIT
#  Version : 1.0.0
# ==============================================================================#
from __future__ import annotations

import ast
import datetime as _dt
import hashlib
import importlib.metadata as _md
import json
import logging
import os
import platform
import re
import sys
import tempfile
from typing import Any, Dict, Final, List, Mapping, Optional, Sequence, Set, Tuple

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)
if not logger.handlers:
    # Audit trail is routed to stderr, never stdout: stdout is reserved as the
    # machine-readable JSON channel for the CLI entry point, and interleaving
    # log records into it would corrupt downstream `json.load` consumers.
    _h = logging.StreamHandler(sys.stderr)
    _h.setFormatter(logging.Formatter("%(asctime)s - %(levelname)s - %(message)s"))
    logger.addHandler(_h)

# ------------------------------------------------------------------------------
# Authoritative pin registries. Resolved 2026-07-26 against PyPI for
# --python-version 3.11 --python-platform x86_64-manylinux2014.
# ------------------------------------------------------------------------------
DIRECT_PINS: Final[Dict[str, str]] = {
    "numpy": "2.4.6",
    "pandas": "2.3.3",
    "scipy": "1.16.3",
    "matplotlib": "3.11.1",
    "sympy": "1.14.0",
    "pydantic": "2.13.4",
    "linearmodels": "7.0",
}

TRANSITIVE_PINS: Final[Dict[str, str]] = {
    "statsmodels": "0.14.6",
    "pyhdfe": "0.2.0",
    "formulaic": "1.2.2",
    "mypy-extensions": "1.1.0",
    "interface-meta": "2.0.1",
    "narwhals": "2.24.0",
    "wrapt": "2.2.2",
    "patsy": "1.0.2",
    "mpmath": "1.3.0",
    "pydantic-core": "2.46.4",
    "annotated-types": "0.8.0",
    "typing-inspection": "0.4.2",
    "typing-extensions": "4.16.0",
    "contourpy": "1.3.3",
    "cycler": "0.12.1",
    "fonttools": "4.63.0",
    "kiwisolver": "1.5.0",
    "pillow": "12.3.0",
    "pyparsing": "3.3.2",
    "packaging": "26.2",
    "python-dateutil": "2.9.0.post0",
    "six": "1.17.0",
    "pytz": "2026.3.post1",
    "tzdata": "2026.3",
}

# Top-level import name -> PyPI distribution name, for the cases where the two
# differ or where importlib.metadata cannot resolve the mapping offline.
IMPORT_TO_DISTRIBUTION: Final[Dict[str, str]] = {
    "numpy": "numpy",
    "pandas": "pandas",
    "scipy": "scipy",
    "matplotlib": "matplotlib",
    "sympy": "sympy",
    "pydantic": "pydantic",
    "linearmodels": "linearmodels",
    "statsmodels": "statsmodels",
    "PIL": "pillow",
    "dateutil": "python-dateutil",
    "mpl_toolkits": "matplotlib",
}

# Distributions whose import name never appears in source but which must never be
# installed from PyPI because a same-named stdlib module exists (typosquat guard).
STDLIB_SHADOW_BLOCKLIST: Final[Set[str]] = {
    "copy", "types", "typing", "re", "io", "json", "math", "platform",
    "dataclasses", "datetime", "hashlib", "logging", "os", "subprocess",
    "sys", "tempfile", "zipfile", "inspect", "unittest",
}


def synthesize_requirements_manifest(
    source_module_path: str | os.PathLike[str],
    output_path: str | os.PathLike[str],
    direct_pins: Mapping[str, str] = DIRECT_PINS,
    transitive_pins: Mapping[str, str] = TRANSITIVE_PINS,
    import_to_distribution: Mapping[str, str] = IMPORT_TO_DISTRIBUTION,
    supported_python: Tuple[Tuple[int, int], Tuple[int, int]] = ((3, 11), (3, 14)),
    extra_header_lines: Optional[Sequence[str]] = None,
    verify_installed: bool = True,
    strict: bool = True,
    emit_file: bool = True,
) -> Dict[str, Any]:
    """Synthesise, validate and emit a fully pinned ``requirements.txt``.

    The routine performs a static (non-executing) audit of a target module's
    import block and reconciles it against an authoritative pin registry, so
    that the emitted manifest is provably a superset of the module's runtime
    dependency surface and provably free of unpinned or shadowed distributions.

    Pipeline
    --------
    1. **Static extraction.** The source is parsed with :mod:`ast`; no code is
       executed, so the audit is safe on untrusted or non-importable sources.
       ``import a.b.c`` and ``from a.b import x`` both reduce to root token ``a``;
       relative imports (``level > 0``) are intra-package and are discarded.
    2. **Partition.** Roots are split against :data:`sys.stdlib_module_names`
       (CPython >= 3.10). Standard-library roots require no distribution and are
       recorded for audit completeness only.
    3. **Name resolution.** Third-party roots are mapped to PEP 503-normalised
       PyPI distribution names via the supplied table, with
       :func:`importlib.metadata.packages_distributions` as a runtime fallback.
    4. **Closure validation.** Every resolved distribution must appear in
       ``direct_pins``; every pin (direct and transitive) must be an exact
       ``==`` version. Blocklisted stdlib-shadowing names are rejected outright.
    5. **Environment reconciliation.** Optionally compares each pin against the
       installed distribution version and reports drift without mutating state.
    6. **Deterministic emission.** The manifest body is rendered in a fixed
       order (direct block sorted, then transitive block sorted), digested with
       SHA-256, and written atomically via ``os.replace`` so a partially written
       manifest can never be observed by a concurrent reader.

    Parameters
    ----------
    source_module_path
        Filesystem path to the ``.py`` module whose import block defines the
        runtime dependency surface (here: the arXiv:2607.15385 implementation).
    output_path
        Destination path for the emitted manifest.
    direct_pins
        Mapping ``{distribution: exact_version}`` for directly imported
        distributions. Keys must be PEP 503-normalisable.
    transitive_pins
        Mapping ``{distribution: exact_version}`` completing the dependency
        closure. Enables ``pip install --no-deps`` audited installation.
    import_to_distribution
        Override table for import-name to distribution-name resolution
        (e.g. ``PIL -> pillow``, ``dateutil -> python-dateutil``).
    supported_python
        Half-open interval ``((major, minor), (major, minor))`` recorded in the
        manifest header and checked against the running interpreter.
    extra_header_lines
        Additional provenance comment lines injected into the header verbatim.
    verify_installed
        If ``True``, reconcile pins against ``importlib.metadata`` versions.
    strict
        If ``True``, raise :class:`ValueError` on any unpinned import,
        non-exact pin, or blocklisted name. If ``False``, defects are logged
        and surfaced in the returned report only.
    emit_file
        If ``False``, the manifest text and digest are computed and returned but
        no file is written (dry-run / CI drift check).

    Returns
    -------
    Dict[str, Any]
        Audit report with keys: ``generated_at_utc``, ``source_module``,
        ``output_path``, ``interpreter``, ``stdlib_imports``,
        ``third_party_imports``, ``resolved_distributions``, ``direct_pins``,
        ``transitive_pins``, ``unpinned_distributions``, ``non_exact_pins``,
        ``blocklisted``, ``installed_drift``, ``manifest_sha256``,
        ``manifest_text``, ``n_requirements``, ``strict``, ``emitted``.

    Raises
    ------
    FileNotFoundError
        If ``source_module_path`` does not exist.
    SyntaxError
        If the source module is not parseable Python.
    ValueError
        If ``strict`` is ``True`` and any validation defect is detected.

    Notes
    -----
    The returned ``manifest_sha256`` is computed over the requirement lines
    only, excluding the timestamped header, so the digest is stable across runs
    and is a valid CI drift sentinel.
    """
    # --- 0. Normalise the two filesystem endpoints to absolute paths so the
    #        emitted provenance record is unambiguous under any working dir.
    src_path: str = os.path.abspath(os.fspath(source_module_path))
    out_path: str = os.path.abspath(os.fspath(output_path))

    # --- 0b. Fail fast and loudly if the audit target is absent; a silent empty
    #         import set would produce a spuriously "clean" manifest.
    if not os.path.isfile(src_path):
        raise FileNotFoundError(f"source module not found: {src_path}")

    # --- 0c. PEP 503 canonicalisation: lower-case, runs of -_. collapse to '-'.
    def _normalise(name: str) -> str:
        return re.sub(r"[-_.]+", "-", name).lower()

    # --- 1. Read the source as UTF-8 text; errors='strict' so a mis-encoded
    #        file is reported rather than silently mangled.
    with open(src_path, "r", encoding="utf-8") as fh:
        source_text: str = fh.read()

    # --- 1b. Parse to an AST. This never executes the module, so the audit is
    #         valid even when the dependencies are not yet installed.
    tree: ast.Module = ast.parse(source_text, filename=src_path)

    # --- 1c. Accumulate the set of ROOT module tokens referenced by any import.
    import_roots: Set[str] = set()

    # --- 1d. Walk every node; ast.walk covers conditional and function-local
    #         imports, which a naive line-regex scan would miss.
    for node in ast.walk(tree):
        # --- `import a.b as c` : the runtime requirement is the root package 'a'.
        if isinstance(node, ast.Import):
            for alias in node.names:
                import_roots.add(alias.name.split(".", 1)[0])
        # --- `from a.b import c` : same root, but level>0 means a relative
        #      intra-package import, which imposes no external requirement.
        elif isinstance(node, ast.ImportFrom):
            if node.level == 0 and node.module:
                import_roots.add(node.module.split(".", 1)[0])

    # --- 2. Standard-library membership. sys.stdlib_module_names is the
    #        authoritative CPython>=3.10 set and needs no network or install.
    stdlib_names: Set[str] = set(getattr(sys, "stdlib_module_names", set()))

    # --- 2b. Partition the roots; sorted() everywhere to keep output determinate.
    stdlib_imports: List[str] = sorted(r for r in import_roots if r in stdlib_names)
    third_party_imports: List[str] = sorted(r for r in import_roots if r not in stdlib_names)

    # --- 3. Runtime fallback map from import name to installed distributions;
    #        wrapped in try/except because it is unavailable on bare interpreters.
    try:
        discovered: Mapping[str, List[str]] = _md.packages_distributions()
    except Exception:  # pragma: no cover - defensive, environment dependent
        discovered = {}

    # --- 3b. Resolve each third-party root to exactly one normalised dist name.
    resolved: Dict[str, str] = {}
    unresolved: List[str] = []
    for root in third_party_imports:
        # --- Explicit override table wins: it is curated and offline-stable.
        if root in import_to_distribution:
            resolved[root] = _normalise(import_to_distribution[root])
        # --- Otherwise consult the installed-metadata map (first entry, sorted).
        elif root in discovered and discovered[root]:
            resolved[root] = _normalise(sorted(discovered[root])[0])
        # --- Last resort: assume import name == distribution name, and record it
        #      as unresolved so the caller can audit the assumption.
        else:
            resolved[root] = _normalise(root)
            unresolved.append(root)

    # --- 4. Normalise both pin registries once, so all later comparisons are
    #        performed in the same PEP 503 namespace.
    norm_direct: Dict[str, str] = {_normalise(k): v for k, v in direct_pins.items()}
    norm_transitive: Dict[str, str] = {_normalise(k): v for k, v in transitive_pins.items()}

    # --- 4b. Any imported distribution absent from the DIRECT registry is an
    #         unpinned runtime dependency: the primary defect class.
    unpinned: List[str] = sorted({d for d in resolved.values() if d not in norm_direct})

    # --- 4c. A pin is admissible only if it is an exact PEP 440 release string;
    #         ranges destroy reproducibility and are rejected here.
    version_re: re.Pattern[str] = re.compile(r"^[0-9]+(\.[0-9]+)*((a|b|rc|\.post|\.dev)[0-9]+)*$")
    non_exact: List[str] = sorted(
        f"{k}=={v}"
        for k, v in {**norm_direct, **norm_transitive}.items()
        if not version_re.match(v)
    )

    # --- 4d. Reject any pin whose name shadows a stdlib module (typosquat guard).
    blocklisted: List[str] = sorted(
        k for k in {**norm_direct, **norm_transitive} if k in STDLIB_SHADOW_BLOCKLIST
    )

    # --- 4e. A direct/transitive key collision means the closure is ambiguous.
    overlap: List[str] = sorted(set(norm_direct) & set(norm_transitive))

    # --- 5. Reconcile pins against what is actually importable in this env.
    installed_drift: Dict[str, Dict[str, Optional[str]]] = {}
    if verify_installed:
        for dist, pinned in sorted({**norm_direct, **norm_transitive}.items()):
            # --- importlib.metadata raises if the distribution is absent; absence
            #      is itself reportable drift, not an error.
            try:
                found: Optional[str] = _md.version(dist)
            except Exception:
                found = None
            # --- Record only genuine mismatches to keep the report signal-dense.
            if found != pinned:
                installed_drift[dist] = {"pinned": pinned, "installed": found}

    # --- 6. Interpreter conformance check against the declared support window.
    lo, hi = supported_python
    running: Tuple[int, int] = (sys.version_info.major, sys.version_info.minor)
    python_ok: bool = lo <= running < hi

    # --- 6b. Render the requirement BODY: direct block then transitive block,
    #         each alphabetically sorted. This ordering is the digest domain.
    body_lines: List[str] = []
    body_lines.append("# --- direct runtime dependencies ---")
    for dist in sorted(norm_direct):
        body_lines.append(f"{dist}=={norm_direct[dist]}")
    body_lines.append("")
    body_lines.append("# --- transitive closure (pinned; enables pip install --no-deps) ---")
    for dist in sorted(norm_transitive):
        body_lines.append(f"{dist}=={norm_transitive[dist]}")

    # --- 6c. Digest the body only (never the timestamp) so the hash is a stable
    #         CI sentinel: any pin change moves it, a re-run alone does not.
    body_text: str = "\n".join(body_lines) + "\n"
    manifest_sha256: str = hashlib.sha256(body_text.encode("utf-8")).hexdigest()

    # --- 7. Build the provenance header around the digested body.
    now_utc: str = _dt.datetime.now(_dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    header: List[str] = [
        "# ==============================================================================#",
        "#  requirements.txt - AUTOGENERATED by build_requirements_manifest.py",
        f"#  Generated (UTC)   : {now_utc}",
        f"#  Source module     : {os.path.basename(src_path)}",
        f"#  Supported Python  : >={lo[0]}.{lo[1]},<{hi[0]}.{hi[1]}",
        f"#  Generator runtime : CPython {platform.python_version()} / {platform.system()}",
        f"#  Body SHA-256      : {manifest_sha256}",
        f"#  Requirements      : {len(norm_direct)} direct + {len(norm_transitive)} transitive",
        "#  Install (audited) : python -m pip install --no-deps -r requirements.txt",
        "# ==============================================================================#",
    ]
    # --- 7b. Append caller-supplied provenance lines verbatim, comment-prefixed.
    for line in extra_header_lines or []:
        header.append(f"#  {line}")
    header.append("")

    # --- 7c. Final manifest text = header + digested body.
    manifest_text: str = "\n".join(header) + "\n" + body_text

    # --- 8. Aggregate every defect class into one report structure.
    defects: Dict[str, Any] = {
        "unpinned_distributions": unpinned,
        "non_exact_pins": non_exact,
        "blocklisted": blocklisted,
        "direct_transitive_overlap": overlap,
        "unresolved_import_names": sorted(unresolved),
        "python_version_unsupported": [] if python_ok else [f"{running[0]}.{running[1]}"],
    }

    # --- 8b. In strict mode any non-empty defect list aborts before emission,
    #         so a defective manifest is never written to disk.
    if strict and any(defects.values()):
        raise ValueError(f"manifest validation failed: {json.dumps(defects, sort_keys=True)}")

    # --- 8c. In permissive mode, surface defects on the audit log instead.
    for key, val in defects.items():
        if val:
            logger.warning("manifest defect [%s]: %s", key, val)

    # --- 9. Atomic write: materialise into a temp file in the SAME directory
    #        (so os.replace is a same-filesystem rename), fsync, then swap.
    emitted: bool = False
    if emit_file:
        out_dir: str = os.path.dirname(out_path) or "."
        os.makedirs(out_dir, exist_ok=True)
        fd, tmp_path = tempfile.mkstemp(prefix=".req-", suffix=".tmp", dir=out_dir)
        try:
            # --- newline="\n" forces LF endings on every OS: byte-identical
            #      manifests across Windows/Linux CI runners.
            with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(manifest_text)
                fh.flush()
                os.fsync(fh.fileno())
            os.replace(tmp_path, out_path)
            emitted = True
        except BaseException:
            # --- Never leave a stray temp file behind on any failure path.
            if os.path.exists(tmp_path):
                os.unlink(tmp_path)
            raise
        logger.info("manifest written: %s (sha256=%s)", out_path, manifest_sha256[:16])

    # --- 10. Return the immutable audit record for downstream logging/tests.
    return {
        "generated_at_utc": now_utc,
        "source_module": src_path,
        "output_path": out_path if emitted else None,
        "interpreter": {
            "version": platform.python_version(),
            "supported": python_ok,
            "implementation": platform.python_implementation(),
            "platform": platform.platform(),
        },
        "stdlib_imports": stdlib_imports,
        "third_party_imports": third_party_imports,
        "resolved_distributions": resolved,
        "direct_pins": dict(sorted(norm_direct.items())),
        "transitive_pins": dict(sorted(norm_transitive.items())),
        **defects,
        "installed_drift": installed_drift,
        "manifest_sha256": manifest_sha256,
        "manifest_text": manifest_text,
        "n_requirements": len(norm_direct) + len(norm_transitive),
        "strict": strict,
        "emitted": emitted,
    }


if __name__ == "__main__":
    # --- CLI contract: argv[1] = module to audit, argv[2] = manifest to emit.
    _src = sys.argv[1] if len(sys.argv) > 1 else __file__
    _out = sys.argv[2] if len(sys.argv) > 2 else "requirements.generated.txt"
    _report = synthesize_requirements_manifest(
        source_module_path=_src,
        output_path=_out,
        strict=False,
        verify_installed=True,
        extra_header_lines=[
            "Project: Algorithmic Intermediation and the International",
            "         Transmission of U.S. Monetary Policy (arXiv:2607.15385)",
        ],
    )
    # --- Emit the audit record (minus the bulky manifest body) as sorted JSON.
    print(json.dumps({k: v for k, v in _report.items() if k != "manifest_text"},
                     indent=2, sort_keys=True, default=str))
