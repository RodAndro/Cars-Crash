# Developer Tools

Run these commands from the repository root. The scripts resolve project paths relative to their location, so they also work after cloning elsewhere.

## Verification

```powershell
python tools/verify_project.py
```

## Report

```powershell
python tools/generate_project_report.py
```

The report generator writes `docs/Crown_Rush_Project_Report.pdf` and requires ReportLab.

## Generators

The remaining scripts generate or update scenes and assets. They can overwrite project files, so run them only when intentionally regenerating those resources.