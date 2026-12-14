from pathlib import Path
import subprocess
import tempfile


def office_convert(source, destination, kind, office_bin):
    if not office_bin or not Path(office_bin).is_file():
        raise ValueError("Existing LibreOffice executable required for WMF/EMF or XLS")
    if source.suffix.lower() == ".pdf" or kind not in {"png", "xlsx"}:
        raise ValueError("Use the dedicated PDF reader; Office conversion supports images and workbooks")
    destination.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="biotracebench-office-") as temp:
        profile = Path(temp) / "profile"
        profile.mkdir()
        # Prevent source documents from running macros or refreshing external links.
        (profile / "registrymodifications.xcu").write_text(
            '<?xml version="1.0"?><oor:items xmlns:oor="http://openoffice.org/2001/registry">'
            '<item oor:path="/org.openoffice.Office.Common/Security/Scripting">'
            '<prop oor:name="MacroSecurityLevel" oor:op="fuse"><value>3</value></prop></item>'
            '</oor:items>')
        command = [str(office_bin), "-env:UserInstallation=" + profile.as_uri(),
                   "--headless", "--norestore", "--nodefault", "--convert-to",
                   "png:draw_png_Export" if kind == "png" else "xlsx:Calc MS Excel 2007 XML",
                   "--outdir", str(destination), str(source)]
        result = subprocess.run(command, capture_output=True, text=True, timeout=120)
        target = destination / (source.stem + "." + kind)
        if result.returncode or not target.is_file():
            raise ValueError("Office conversion did not produce " + target.name)
        return target
