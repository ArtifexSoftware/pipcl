import os
import sys
import tempfile


try:
    import pipcl
except ImportError:
    # This only happens if we are run directly without use of pyproject.toml,
    # e.g. setup.py sdist.
    sys.path.insert(0, 'src')
    import pipcl


def build():
    ret = [
            ('src/pipcl.py', 'pipcl/__init__.py'),
            ('src/wdev.py', 'pipcl/wdev.py'),
            ]
    if os.environ.get('PIPCL_BUILD_DOCS') != '0':
        # Also include docs. We run sphinx-build in a separate venv.
        with tempfile.TemporaryDirectory(prefix='pipcl-') as dir_path:
            prefix = 'setup.py:build():docs: '
            pipcl.run([
                    sys.executable,
                    '-m',
                    'venv',
                    dir_path,
                    ],
                    prefix=prefix,
                    )
            if pipcl.windows():
                command = f'{dir_path}/Scripts/activate'
            else:
                command = f'. {dir_path}/bin/activate'
            command += ' && pip install sphinx && sphinx-build -M html docs docs/_build'
            pipcl.run(command, prefix=prefix)
        top = 'docs/_build/html/'
        for dirpath, dirnames, filenames in os.walk(top):
            for filename in filenames:
                path = f'{dirpath}/{filename}'
                ret.append((path, f'pipcl/docs/{dirpath[len(top):]}/'))
    return ret


def sdist():
    return pipcl.git_items('.')


p = pipcl.Package(
        'pipcl',
        version = '14',
        requires_dist=[
                'filelock',
                'packaging',
                'pip',
                ],
        description='README.rst',
        summary='Python packaging operations, including PEP-517 support, for use by a setup.py script.',
        author='Artifex',
        author_email='julian.smith@artifex.com',
        classifier='License :: OSI Approved :: GNU Affero General Public License v3',
        license='GNU AFFERO GPL 3.0',
        project_url=[
                'homepage, https://github.com/ArtifexSoftware/pipcl',
                ],
        fn_build = build,
        fn_sdist = sdist,
        )


build_wheel = p.build_wheel
build_sdist = p.build_sdist


if __name__ == '__main__':
    p.handle_argv(sys.argv)
