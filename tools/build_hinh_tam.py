#!/usr/bin/env python3
"""Ve bo hinh tam cho game Zombie Town Survival va dong goi thanh unity/ZombieTown-HinhTam.unitypackage.

Doi ca bo hinh mot luc: sua tools/hinh_tam/phong_cach.json (mau, do bao hoa, do sang, bong, vien) roi chay lai.
GUID va ma sprite tinh tu ten file nen co dinh: nhap goi moi vao Unity thi hinh trong scene tu doi, khong phai keo lai.
Chay: python3 tools/build_hinh_tam.py [--phong-cach TEN] [--png THU_MUC]
  --png: xuat them tung file PNG ra mot thu muc (de xem hoac dung ngoai Unity).
"""
import argparse, gzip, hashlib, io, os, sys, tarfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools", "hinh_tam"))
import do_vat, nhan_vat, ve  # noqa: E402
import numpy as np  # noqa: E402
from PIL import Image  # noqa: E402

GOC = "Assets/_Game/Art/HinhTam"
OUT = os.path.join(ROOT, "unity", "ZombieTown-HinhTam.unitypackage")
PPU = 64
DUOI = "  userData: \n  assetBundleName: \n  assetBundleVariant: \n"


def bam(s):
    return hashlib.md5(("hinh-tam:" + s).encode()).hexdigest()


def ma_sprite(ten):
    return int(bam("id:" + ten)[:15], 16) + 1


def meta_anh(guid, ten, n, w, h, t):
    """Cai dat nhap: PPU 64, Point, khong nen, cat san khung, dat san diem neo."""
    nx, ny = t["neo"]; b = t.get("vien9", 0); lap = 0 if t.get("lap") else 1
    neo, vien = f"{{x: {nx:.6g}, y: {ny:.6g}}}", f"{{x: {b}, y: {b}, z: {b}, w: {b}}}"
    khung = [(f"{ten}_{i}", ma_sprite(f"{ten}_{i}")) for i in range(n)] if n > 1 else []
    bang = "".join(f"  - first:\n      213: {m}\n    second: {k}\n" for k, m in khung)
    sprites = "".join(f"""    - serializedVersion: 2
      name: {k}
      rect:
        serializedVersion: 2
        x: {i * w}
        y: 0
        width: {w}
        height: {h}
      alignment: 9
      pivot: {neo}
      border: {vien}
      customData: 
      outline: []
      physicsShape: []
      tessellationDetail: -1
      bones: []
      spriteID: {bam("sp:" + k)}
      internalID: {m}
      vertices: []
      indices: 
      edges: []
      weights: []
""" for i, (k, m) in enumerate(khung))
    nen_tang = "".join(f"""  - serializedVersion: 4
    buildTarget: {p}
    maxTextureSize: 2048
    resizeAlgorithm: 0
    textureFormat: -1
    textureCompression: 0
    compressionQuality: 50
    crunchedCompression: 0
    allowsAlphaSplitting: 0
    overridden: 0
    ignorePlatformSupport: 0
    androidETC2FallbackOverride: 0
    forceMaximumCompressionQuality_BC6H_BC7: 0
""" for p in ("DefaultTexturePlatform", "Standalone"))
    return f"""fileFormatVersion: 2
guid: {guid}
TextureImporter:
  internalIDToNameTable:{chr(10) + bang if bang else " []" + chr(10)}  externalObjects: {{}}
  serializedVersion: 13
  mipmaps:
    mipMapMode: 0
    enableMipMap: 0
    sRGBTexture: 1
    linearTexture: 0
    fadeOut: 0
    borderMipMap: 0
    mipMapsPreserveCoverage: 0
    alphaTestReferenceValue: 0.5
    mipMapFadeDistanceStart: 1
    mipMapFadeDistanceEnd: 3
  bumpmap:
    convertToNormalMap: 0
    externalNormalMap: 0
    heightScale: 0.25
    normalMapFilter: 0
    flipGreenChannel: 0
  isReadable: 0
  streamingMipmaps: 0
  streamingMipmapsPriority: 0
  vTOnly: 0
  ignoreMipmapLimit: 0
  grayScaleToAlpha: 0
  generateCubemap: 6
  cubemapConvolution: 0
  seamlessCubemap: 0
  textureFormat: 1
  maxTextureSize: 2048
  textureSettings:
    serializedVersion: 2
    filterMode: 0
    aniso: 1
    mipBias: 0
    wrapU: {lap}
    wrapV: {lap}
    wrapW: {lap}
  nPOTScale: 0
  lightmap: 0
  compressionQuality: 50
  spriteMode: {2 if n > 1 else 1}
  spriteExtrude: 1
  spriteMeshType: {0 if t.get("lap") or t.get("phang") else 1}
  alignment: 9
  spritePivot: {neo}
  spritePixelsToUnits: {PPU}
  spriteBorder: {vien}
  spriteGenerateFallbackPhysicsShape: 1
  alphaUsage: 1
  alphaIsTransparency: 1
  spriteTessellationDetail: -1
  textureType: 8
  textureShape: 1
  singleChannelComponent: 0
  flipbookRows: 1
  flipbookColumns: 1
  maxTextureSizeSet: 0
  compressionQualitySet: 0
  textureFormatSet: 0
  ignorePngGamma: 0
  applyGammaDecoding: 0
  swizzle: 50462976
  cookieLightType: 0
  platformSettings:
{nen_tang}  spriteSheet:
    serializedVersion: 2
    sprites:{chr(10) + sprites if sprites else " []" + chr(10)}    outline: []
    customData: 
    physicsShape: []
    bones: []
    spriteID: {bam("sp:" + ten)}
    internalID: 0
    vertices: []
    indices: 
    edges: []
    weights: []
    secondaryTextures: []
    nameFileIdTable:{chr(10) + "".join(f"      {k}: {m}{chr(10)}" for k, m in khung) if khung else " {}" + chr(10)}  mipmapLimitGroupName: 
  pSDRemoveMatte: 0
{DUOI}"""


def clip(ten, guid_anh, n, fps, lap):
    """Animation Clip doi sprite cua Sprite Renderer tren chinh vat gan Animator."""
    hinh = [f"{{fileID: {ma_sprite(f'{ten}_{i}')}, guid: {guid_anh}, type: 3}}" for i in range(n)]
    khoa = "".join(f"    - time: {i / fps:.7g}\n      value: {r}\n" for i, r in enumerate(hinh))
    return f"""%YAML 1.1
%TAG !u! tag:unity3d.com,2011:
--- !u!74 &7400000
AnimationClip:
  m_ObjectHideFlags: 0
  m_CorrespondingSourceObject: {{fileID: 0}}
  m_PrefabInstance: {{fileID: 0}}
  m_PrefabAsset: {{fileID: 0}}
  m_Name: {ten}
  serializedVersion: 6
  m_Legacy: 0
  m_Compressed: 0
  m_UseHighQualityCurve: 1
  m_RotationCurves: []
  m_CompressedRotationCurves: []
  m_EulerCurves: []
  m_PositionCurves: []
  m_ScaleCurves: []
  m_FloatCurves: []
  m_PPtrCurves:
  - curve:
{khoa}    attribute: m_Sprite
    path: 
    classID: 212
    script: {{fileID: 0}}
  m_SampleRate: {fps}
  m_WrapMode: 0
  m_Bounds:
    m_Center: {{x: 0, y: 0, z: 0}}
    m_Extent: {{x: 0, y: 0, z: 0}}
  m_ClipBindingConstant:
    genericBindings:
    - serializedVersion: 2
      path: 0
      attribute: 0
      script: {{fileID: 0}}
      typeID: 212
      customType: 23
      isPPtrCurve: 1
    pptrCurveMapping:
{"".join(f"    - {r}{chr(10)}" for r in hinh)}  m_AnimationClipSettings:
    serializedVersion: 2
    m_AdditiveReferencePoseClip: {{fileID: 0}}
    m_AdditiveReferencePoseTime: 0
    m_StartTime: 0
    m_StopTime: {n / fps:.7g}
    m_OrientationOffsetY: 0
    m_Level: 0
    m_CycleOffset: 0
    m_HasAdditiveReferencePose: 0
    m_LoopTime: {int(lap)}
    m_LoopBlend: 0
    m_LoopBlendOrientation: 0
    m_LoopBlendPositionY: 0
    m_LoopBlendPositionXZ: 0
    m_KeepOriginalOrientation: 0
    m_KeepOriginalPositionY: 1
    m_KeepOriginalPositionXZ: 0
    m_HeightFromFeet: 0
    m_Mirror: 0
  m_EditorCurves: []
  m_EulerEditorCurves: []
  m_HasGenericRootTransform: 0
  m_HasMotionFloatCurves: 0
  m_Events: []
"""


def cac_hinh():
    """(thu muc, ten, cac khung, tuy chon) cua ca bo."""
    for tm, ten, fps, lap, ds in nhan_vat.tat_ca():
        yield tm, ten, ds, dict(neo=(.5, 0), fps=fps, lap_lai=lap)
    yield from do_vat.tat_ca()


def main():
    p = argparse.ArgumentParser(); p.add_argument("--phong-cach"); p.add_argument("--png"); a = p.parse_args()
    ve.chon(a.phong_cach)
    muc = {GOC: None}  # duong dan -> (du lieu, meta); None la thu muc
    for tm, ten, ds, t in cac_hinh():
        duong = f"{GOC}/{tm}/{ten}.png"; guid = bam(duong); n, w, h = len(ds), ds[0].w, ds[0].h
        muc[f"{GOC}/{tm}"] = None
        b = io.BytesIO(); Image.fromarray(np.concatenate([k.a for k in ds], 1), "RGBA").save(b, "PNG", optimize=True)
        muc[duong] = (b.getvalue(), meta_anh(guid, ten, n, w, h, t))
        if n > 1 and t.get("fps"):
            muc[f"{GOC}/Animations"] = None; d = f"{GOC}/Animations/{ten}.anim"
            muc[d] = (clip(ten, guid, n, t["fps"], t["lap_lai"]).encode(), f"fileFormatVersion: 2\nguid: {bam(d)}\nNativeFormatImporter:\n  externalObjects: {{}}\n  mainObjectFileID: 7400000\n{DUOI}")
        if a.png:
            os.makedirs(os.path.join(a.png, tm), exist_ok=True); open(os.path.join(a.png, tm, ten + ".png"), "wb").write(b.getvalue())
    raw = io.BytesIO()
    with tarfile.open(fileobj=raw, mode="w", format=tarfile.USTAR_FORMAT) as tar:
        def them(ten, data=None):
            i = tarfile.TarInfo(ten)
            i.type, i.mode, i.size = (tarfile.DIRTYPE, 0o755, 0) if data is None else (tarfile.REGTYPE, 0o644, len(data))
            tar.addfile(i, None if data is None else io.BytesIO(data))
        for d in sorted(muc):
            g = bam(d); x = muc[d]; them(g)
            if x:
                them(g + "/asset", x[0])
            them(g + "/asset.meta", (x[1] if x else f"fileFormatVersion: 2\nguid: {g}\nfolderAsset: yes\nDefaultImporter:\n  externalObjects: {{}}\n{DUOI}").encode())
            them(g + "/pathname", d.encode())
    with open(OUT, "wb") as f, gzip.GzipFile("", "wb", fileobj=f, mtime=0) as g:
        g.write(raw.getvalue())
    dem = lambda e: sum(d.endswith(e) for d in muc)
    print(f"{dem('.png')} file hinh, {dem('.anim')} animation -> {os.path.relpath(OUT)} ({os.path.getsize(OUT) // 1024} KB)")


if __name__ == "__main__":
    main()
