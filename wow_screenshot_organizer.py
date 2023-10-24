import os
import shutil
import time

SOURCE_DIR = "G:\Games\Blizzard\World of Warcraft"
TARGET_DIR = "H:\Media\Screenshots\World of Warcraft"
GAMES = ["_retail_", "_classic_"]

for GAME in GAMES:
    SCREENSHOT_DIR = os.path.join(SOURCE_DIR, GAME, "Screenshots")
    DESTINATION_DIR = os.path.join(TARGET_DIR, GAME)

    print("=" * 80)
    print(GAME)
    print("=" * 80)
    print()

    for counter, filename in enumerate(os.listdir(SCREENSHOT_DIR)):
        source_path = os.path.join(SCREENSHOT_DIR, filename)
        print("-" * 80)
        print("[%02d] Processing file [%s]" % (counter, source_path))

        if filename.startswith("WoWScrnShot") and (filename.endswith(".jpg") or filename.endswith(".png")):
            datestamp = filename[12:18]
            mm = datestamp[0:2]
            dd = datestamp[2:4]
            yyyy = "20" + datestamp[4:6]
            destination_directory = os.path.join(DESTINATION_DIR, yyyy, mm, dd)
            destination_path = os.path.join(destination_directory, filename)
            if not os.path.exists(destination_directory):
                os.makedirs(destination_directory)
                print("      Created directory [%s]" % destination_directory)
            shutil.move(source_path, destination_path)
            print("      Moved file [%s] to [%s]" %
                  (source_path, destination_path))
        else:
            print("      File [%s] ignored" % source_path)
