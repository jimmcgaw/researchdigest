#!/usr/bin/env python

from podcastfy.client import generate_podcast

EBOOK_FILE_PATH = "../ebooks/Generative AI Security Theories and Practices.pdf"
PODCAST_AUDIO_FILE_PATH = "../audiofiles/podcasts/Generative_AI_Security_Theories_and_Practices"



if __name__ == "__main__":
    generate_podcast(
        documents=[EBOOK_FILE_PATH],
        output_path=PODCAST_AUDIO_FILE_PATH,
    )