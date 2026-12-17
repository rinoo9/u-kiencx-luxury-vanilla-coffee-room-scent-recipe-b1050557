import os

ENTRY = """Hotel-Lobby Vanilla Coffee Simmer
Ratio 4:2:1:1 for one small saucepan: 2 cups water, 1/2 cup used coffee grounds, 2 tbsp brown sugar, 1 tsp vanilla extract, 1/2 tsp cinnamon, one 3-inch orange-peel strip, pinch of salt.
1. Stir all but the vanilla into the water. Lowest heat until steam rises (~5 min); never boil or leave unattended.
2. Add vanilla, simmer 20 min, top up with 1/2 cup hot water if the level halves. Salted brown sugar melts into caramel, so the room smells like a cafe pastry case, not a coffee pot.
3. Heat off, rest 10 min. Strain, refrigerate, re-simmer once next day, then discard.
Swap: no used grounds, use 2 tbsp instant coffee, halve sugar; no vanilla extract, use 1 tsp vanilla sugar, skip salt."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(os.path.abspath(out_dir), "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)

if __name__ == "__main__":
    main()
