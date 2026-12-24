"""The skill's 'highlighter' captions, sized for a phone: bigger, at 80% height (above the Reels buttons).
Same arguments as burn_captions.py."""
import multiprocessing as mp, os, sys
sys.path.insert(0, os.path.expanduser("~/.claude/skills/cinematic-film/scripts"))
import burn_captions, captions
from engine import text_width
base = captions.Captions._highlighter
def tall(self, cv, c, t):
    size = 66.; words = [w.upper() for w, _ in c["words"]]
    tot = sum(text_width(self.res, w, size, "cond", .03) for w in words) + size * .28 * (len(words) - 1)
    H = self.H; self.k = min(1.05 * self.W / 1080, .87 * self.W / (tot + 52)); self.H = H * .80 / .897
    base(self, cv, c, t); self.H = H
captions.Captions._highlighter = tall
if __name__ == "__main__":
    mp.set_start_method("fork"); burn_captions.main()
