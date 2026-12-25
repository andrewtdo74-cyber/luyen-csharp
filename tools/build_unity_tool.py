#!/usr/bin/env python3
"""Dong goi unity/LuyenCSharp thanh unity/LuyenCSharp.unitypackage (nut Tai cong cu o trang Game cua toi).

File .unitypackage la tar.gz, moi asset mot thu muc ten bang GUID: asset, asset.meta, pathname.
GUID tinh tu duong dan nen co dinh: nhap ban moi se de len ban cu chu khong tao ban sao.
Chay: python3 tools/build_unity_tool.py
"""
import gzip, hashlib, io, os, tarfile

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "unity")
OUT = os.path.join(ROOT, "LuyenCSharp.unitypackage")
IMPORTER = {
    ".cs": "MonoImporter:\n  externalObjects: {}\n  serializedVersion: 2\n  defaultReferences: []\n  executionOrder: 0\n  icon: {instanceID: 0}\n",
    ".asmdef": "AssemblyDefinitionImporter:\n  externalObjects: {}\n",
    "": "DefaultImporter:\n  externalObjects: {}\n",
}
TAIL = "  userData: \n  assetBundleName: \n  assetBundleVariant: \n"


def main():
    items = []
    for d, ds, fs in os.walk(os.path.join(ROOT, "LuyenCSharp")):
        ds.sort()
        items += [(d, None)] + [(os.path.join(d, f), open(os.path.join(d, f), "rb").read()) for f in sorted(fs) if os.path.splitext(f)[1] in (".cs", ".asmdef")]
    raw = io.BytesIO()
    with tarfile.open(fileobj=raw, mode="w", format=tarfile.USTAR_FORMAT) as t:
        def them(name, data=None):
            i = tarfile.TarInfo(name)
            if data is None:
                i.type, i.mode = tarfile.DIRTYPE, 0o755
            else:
                i.size, i.mode = len(data), 0o644
            t.addfile(i, io.BytesIO(data) if data is not None else None)
        for p, data in items:
            path = "Assets/" + os.path.relpath(p, ROOT).replace(os.sep, "/")
            guid = hashlib.md5(("luyen-csharp:" + path).encode()).hexdigest()
            meta = f"fileFormatVersion: 2\nguid: {guid}\n" + ("folderAsset: yes\n" if data is None else "") + IMPORTER["" if data is None else os.path.splitext(p)[1]] + TAIL
            them(guid)
            if data is not None:
                them(guid + "/asset", data)
            them(guid + "/asset.meta", meta.encode())
            them(guid + "/pathname", path.encode())
    with open(OUT, "wb") as f, gzip.GzipFile("", "wb", fileobj=f, mtime=0) as g:
        g.write(raw.getvalue())
    print(f"{len(items)} muc -> {os.path.relpath(OUT)}")


if __name__ == "__main__":
    main()
