"""python3 soundtrack.py N : soundtrack.py of project 19, run with this project's episodes.py and audio."""
import runpy, sys; import episodes; from icons import NAMES; episodes.ICONS = sorted(NAMES)
runpy.run_path("../19_uk_theory_quiz/soundtrack.py", run_name="__main__")
