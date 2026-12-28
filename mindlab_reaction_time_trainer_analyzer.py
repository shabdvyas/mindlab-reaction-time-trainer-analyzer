import random,statistics
def analyse(trials,label):
    print(f"{label}: n={len(trials)} mean {statistics.mean(trials):.0f} ms median {statistics.median(trials):.0f} ms best {min(trials)} worst {max(trials)} stdev {statistics.pstdev(trials):.0f}")
    first=statistics.mean(trials[:5]); last=statistics.mean(trials[-5:])
    print(f" First 5 avg {first:.0f} ms -> last 5 avg {last:.0f} ms ({'improving' if last<first else 'fatiguing'})")
def main():
    random.seed(7)
    beginner=[random.randint(320,520) for _ in range(20)]
    practised=[random.randint(210,330) for _ in range(20)]
    analyse(beginner,"Beginner session"); analyse(practised,"Practised session")
    print("Typical human visual reaction time: ~250 ms. Gamers often reach 180-220 ms.")
if __name__=="__main__": main()
