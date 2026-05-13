import yaml
from ios_version import show_version
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
ROOT_DIR = BASE_DIR.parent

INVENTORY_FILE = ROOT_DIR / "inventory" / "ios-devices.yml"
OUTPUT_FILE = "output/ios-version.txt"


def load_devices():
    with open(INVENTORY_FILE, "r") as f:
        return yaml.safe_load(f)["devices"]

def main():
    devices = load_devices()

    with open(OUTPUT_FILE, "w") as outfile:
        for device in devices:
            iosver_output = show_version(device)

            outfile.write(f"\n===== {device['name']} =====\n")
            outfile.write(iosver_output)
            outfile.write("\n")

    print("IOS version retrieval completed successfully")

if __name__ == "__main__":
    main()

