#!/usr/bin/env python3
"""Kiem tra cong cu Unity Editor (unity/LuyenCSharp): bien dich voi UnityEditor.dll that (NuGet Unity3D.SDK 2021.1) cho Windows va macOS,
roi chay unity/test/Program.cs (so tren may va goi mang). Can dotnet 8 va mang toi nuget.org. Khong thay duoc viec mo thu trong Unity that.
Chay: python3 tools/verify_unity_tool.py
"""
import os, subprocess, sys, tempfile

U = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "unity")
SDK = """<Project Sdk="Microsoft.NET.Sdk"><PropertyGroup><TargetFramework>netstandard2.1</TargetFramework><LangVersion>9</LangVersion><EnableDefaultCompileItems>false</EnableDefaultCompileItems>
<DefineConstants>$(DefineConstants);$(Os)</DefineConstants><NoWarn>NU1701;NU1702</NoWarn></PropertyGroup><ItemGroup><Compile Include="%s/LuyenCSharp/Editor/*.cs"/>
<PackageReference Include="Unity3D.SDK" Version="2021.1.14.1"/></ItemGroup></Project>""" % U
RUN = """<Project Sdk="Microsoft.NET.Sdk"><PropertyGroup><OutputType>Exe</OutputType><TargetFramework>net8.0</TargetFramework><EnableDefaultCompileItems>false</EnableDefaultCompileItems></PropertyGroup>
<ItemGroup><Compile Include="%s/test/Program.cs"/><Compile Include="%s/LuyenCSharp/Editor/SoMay.cs"/><Compile Include="%s/LuyenCSharp/Editor/MayChu.cs"/></ItemGroup></Project>""" % (U, U, U)


def main():
    bad = 0
    with tempfile.TemporaryDirectory(prefix="unity_tool_") as wd:
        for ten, proj, args in [("bien dich Windows", SDK, ["build", "-p:Os=UNITY_EDITOR_WIN"]), ("bien dich macOS", SDK, ["build", "-p:Os=UNITY_EDITOR_OSX"]), ("chay thu", RUN, ["run"])]:
            d = os.path.join(wd, ten.replace(" ", "_")); os.mkdir(d)
            open(os.path.join(d, "p.csproj"), "w").write(proj)
            r = subprocess.run(["dotnet", *args], cwd=d, capture_output=True, text=True)
            print(("OK   " if r.returncode == 0 else "HONG ") + ten)
            if r.returncode or args == ["run"]:
                print(r.stdout[-4000:] + r.stderr[-1500:])
            bad += r.returncode != 0
    sys.exit(bad)


if __name__ == "__main__":
    main()
