import os
import zipfile

import pipcl


def test_zipfile_writestr():
    # Check pipcl.zipfile_writestr() creates file that extracts with correct
    # mode flags.
    root = os.path.normpath(f'{__file__}/../..')
    
    path_zf = f'{root}/tests/zipfile_writestr_test.zip'
    name = 'test_zip_out.txt'
    path_extracted = f'{root}/tests/{name}'
    
    mode = 0o644
    with zipfile.ZipFile(path_zf, 'w') as zf:
        pipcl.zipfile_writestr(zf, name, 'hello world.', 0o644)
    
    pipcl.fs_remove(path_extracted)
    
    with zipfile.ZipFile(path_zf) as zf:
        zf.extractall(f'{root}/tests')
    
    assert os.path.isfile(path_extracted)
    st = os.stat(path_extracted)
    print(f'{st=}')
    if pipcl.windows():
        # We don't expect extracted file to have specified unix permissions.
        pass
    else:
        # Extracted mode is modified by umask.
        assert (st.st_mode & mode) == mode


def test_wheel_source_date_epoch(tmp_path, monkeypatch):
    monkeypatch.setenv("SOURCE_DATE_EPOCH", "946684800")  # 2000-01-01 UTC.
    (tmp_path / "pyproject.toml").touch()
    tool = tmp_path / "tool"
    tool.write_bytes(b"payload")
    tool.chmod(0o755)
    package = pipcl.Package(
            "example", "1.0",
            root=str(tmp_path),
            fn_build=lambda: [("tool", "bin/tool"), (b"generated", "version")],
            )
    wheels = []
    for mtime in (1600000000, 1700000000):
        os.utime(tool, (mtime, mtime))
        out = tmp_path / str(mtime)
        wheels.append(out / package.build_wheel(str(out)))
    assert wheels[0].read_bytes() == wheels[1].read_bytes()
    with zipfile.ZipFile(wheels[0]) as zf:
        assert zf.read("bin/tool") == b"payload"
        assert zf.read("version") == b"generated"
        assert zf.getinfo("bin/tool").external_attr >> 16 == tool.stat().st_mode
        for info in zf.infolist():
            assert info.date_time == (2000, 1, 1, 0, 0, 0)
