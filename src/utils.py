import pathlib
# import os
import shutil

def copy_r(src: str | pathlib.Path, dst: str | pathlib.Path):
    """Recursively copy 'src' directory to 'dst'. Clean copy (first delete 'dst').
    Assumed to be run at the root of the project"""


    src_root = pathlib.Path(src)
    dst_root = pathlib.Path(dst)

    if dst_root.is_dir():
        shutil.rmtree(dst_root)

    dst_root.mkdir()

    for entry in src_root.iterdir():
        dst_path = dst_root / entry.relative_to(src_root)
        # copy if it's a file, recurse if it's a directory
        if entry.is_file():
            shutil.copy(entry, dst_path)
        elif entry.is_dir():

            copy_r(entry, dst_path)


if __name__ == "__main__":
    copy_r("static", "public")
