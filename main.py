import os

from mutagen.easymp4 import EasyMP4

def convert_m4a_to_mp4():
    file_paths = os.listdir("audiofiles")
    m4a_file_paths = [file_path for file_path in file_paths if file_path.endswith(".m4a")]

    for file_path in m4a_file_paths:
        os.rename(f"audiofiles/{file_path}", f"audiofiles/{file_path.replace('.m4a', '.mp4')}")



def main():
    convert_m4a_to_mp4()
    # filepath = "audiofiles/The_Four_Pillars_of_AI_Success__Your_Playbook_for_Building_Prod.mp4"
    # with open(filepath, "rb") as f:
    #     audio = EasyMP4(f)
    #     audio['title'] = ['The Art of AI Product Development - Summary']
    #     audio['artist'] = ['Dr. Janna Lipenkova']
    #     audio['album'] = ['The Art of AI Product Development']
    #     audio['date'] = ['2025']

    #     audio.save(filepath)
    #     print(audio.tags)


if __name__ == "__main__":
    main()
