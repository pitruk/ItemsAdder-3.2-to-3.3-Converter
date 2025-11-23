import os
import shutil
import argparse


def copy_all(src, dst):
    """
    Recursively copies an entire folder into the target directory.
    Maintains the relative directory structure.
    """
    if not os.path.exists(src):
        return

    os.makedirs(dst, exist_ok=True)

    for root, dirs, files in os.walk(src):
        rel = os.path.relpath(root, src)
        target_dir = os.path.join(dst, rel)
        os.makedirs(target_dir, exist_ok=True)

        for f in files:
            shutil.copy2(
                os.path.join(root, f),
                os.path.join(target_dir, f)
            )


def migrate_configs(input_dir, output_dir):
    """
    Copies all *.yml configuration files from:
        data/items_packs/{pack}/
    into:
        contents/{pack}/config/
    """
    base = os.path.join(input_dir, "items_packs")
    if not os.path.exists(base):
        return

    for pack in os.listdir(base):
        src_pack = os.path.join(base, pack)
        if not os.path.isdir(src_pack):
            continue

        dst_pack = os.path.join(output_dir, pack, "config")
        os.makedirs(dst_pack, exist_ok=True)

        for file in os.listdir(src_pack):
            if file.endswith(".yml"):
                shutil.copy2(
                    os.path.join(src_pack, file),
                    os.path.join(dst_pack, file)
                )

        print(f"[OK] migrated configs for: {pack}")


def migrate_resourcepack(input_dir, output_dir):
    """
    Copies resource pack files from:
        data/resource_pack/assets/{pack}/...
    into:
        contents/{pack}/resourcepack/assets/{pack}/...
    """
    base = os.path.join(input_dir, "resource_pack", "assets")
    if not os.path.exists(base):
        return

    for pack in os.listdir(base):
        src_pack = os.path.join(base, pack)
        if not os.path.isdir(src_pack):
            continue

        dst_pack = os.path.join(
            output_dir, pack, "resourcepack", "assets", pack
        )
        copy_all(src_pack, dst_pack)

        print(f"[OK] migrated resourcepack for: {pack}")


def main():
    parser = argparse.ArgumentParser(
        description="Convert ItemsAdder 3.2 pack structure into 3.3 format."
    )

    parser.add_argument(
        "-i", "--input",
        default="data",
        help="Path to ItemsAdder 3.2 `data` directory"
    )

    parser.add_argument(
        "-o", "--output",
        default="contents",
        help="Path to output directory"
    )

    args = parser.parse_args()

    print("Converting ItemsAdder pack from 3.2 → 3.3...")
    print(f"Input:  {args.input}")
    print(f"Output: {args.output}")

    migrate_configs(args.input, args.output)
    migrate_resourcepack(args.input, args.output)

    print("\n✔ Conversion finished successfully.")
    print(f"New structure generated in: {args.output}/")


if __name__ == "__main__":
    main()
