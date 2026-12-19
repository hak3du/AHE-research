# Thabang Ngoepe — Security Research & Engineering

A static, GitHub Pages-ready portfolio presenting independent security research, Python engineering, vulnerability analysis and cryptographic research.

## Site experience

- **Hero:** wordless composition with deliberate negative space on the left and a borderless, continuously scrolling image gallery on the right.
- **Gallery:** three vertical image columns with alternating scroll directions and speeds. The sequence is duplicated for a seamless loop.
- **Project presentation:** layered, sticky project panels with restrained reveal transitions and an animated research ticker.
- **Responsive:** desktop and mobile layouts, with reduced-motion support.
- **No build step:** plain HTML, CSS and JavaScript.

## Featured work

The portfolio links to the underlying repositories and describes their current scope:

1. **RAG Security Workbench** — retrieval authorization testing, identity boundaries, scoped HTTP assessment and a synthetic attack-to-fix demonstration.
2. **Web Exposure Intelligence Engine** — evidence-backed web exposure analysis and HTTP response classification.
3. **Quantum Security Investigations** — bounded Python vulnerability reproduction and remediation verification.
4. **Zero Trust Infrastructure Guardrails** — Terraform plan evaluation using OPA/Rego.
5. **Adaptive Hashing Encryption (AHE)** — experimental cryptographic research.

Project descriptions are intentionally bounded by what the repositories implement. In particular, AHE is an experimental prototype, not an established cryptographic standard, independently audited product, FIPS-validated module or production encryption service. Its research repository documents unresolved correctness and service-hardening issues. Do not use it with confidential data, real credentials or production workloads.

## Media sources

- `11.png` and `12.png` — original research visuals stored in this repository.
- Project-interface screenshots — loaded directly from the public `Web-exposure-scanner` repository.
- The QSI mark — loaded from the public `quantum-security-investigations` repository.
- `Analysis.mp3` and `Sir.mp3` — audio files stored in this repository and presented in the media archive.

The external screenshots are presentation media, not independent proof of the security findings shown. Their source repositories remain the authoritative project records.

## Local preview

Run a local static server from the repository root:

```bash
python -m http.server 8080
```

Open http://localhost:8080/.

## Deployment

The site is designed for GitHub Pages from the repository root. Confirm the configured Pages source and deployment branch under **Settings → Pages**. A successful commit does not by itself prove that Pages has published the latest version.

After deployment, verify:
- Images and audio load from the project-site base path.
- External links open safely.
- The stacked cards remain readable on mobile.
- Keyboard navigation and reduced-motion preferences work.
- Browser console and network panel show no missing assets or JavaScript errors.

## Responsible research

All demonstrations are for education, security research and authorised testing. Test only systems owned by the operator or where explicit permission has been granted.
