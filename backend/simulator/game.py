# simulator/game.py
import random
from .commentary import rand_comment
from .crowd import random_cheer, random_groan
from .utils import load_stats, save_stats, load_history, save_history

def simulate_innings(team_players, stats, overs=2):
    # simple innings simulation: for each ball, random runs 0/1/2/3/4/6 or wicket
    balls = overs * 6
    runs = 0
    wickets = 0
    logs = []
    # ensure players exist in stats
    for p in team_players:
        stats.setdefault(p, {"runs": 0, "balls": 0, "wickets": 0, "matches": 0})

    striker_idx = 0
    non_striker_idx = 1 if len(team_players) > 1 else 0

    for b in range(balls):
        if wickets >= len(team_players)-1:
            logs.append("All out.")
            break
        outcome = random.choices(["0","1","2","3","4","6","W"], weights=[30,30,10,5,10,8,7])[0]
        striker = team_players[striker_idx]
        stats[striker]["balls"] += 1

        if outcome == "W":
            wickets += 1
            stats.setdefault(striker, {"runs":0,"balls":0,"wickets":0})
            stats[striker]["wickets"] = stats[striker].get("wickets",0) + 1
            logs.append(f"WICKET! {striker} is out.")
        else:
            r = int(outcome)
            runs += r
            stats[striker]["runs"] += r
            logs.append(f"{striker} scores {r} run(s).")
            if r % 2 == 1:
                # swap strike
                striker_idx, non_striker_idx = non_striker_idx, striker_idx

        # end of over swap at appropriate times
        if (b+1) % 6 == 0:
            striker_idx, non_striker_idx = non_striker_idx, striker_idx

    return {"runs": runs, "wickets": wickets, "logs": logs}

def start_match(team1, team2, overs=2):
    """
    team1 and team2 are lists of player names.
    Returns structured match summary.
    """
    stats = load_stats()
    history = load_history()

    # run innings
    first = simulate_innings(team1, stats, overs=overs)
    second = simulate_innings(team2, stats, overs=overs)

    # determine winner
    if second["runs"] > first["runs"]:
        winner = "team2"
    elif second["runs"] < first["runs"]:
        winner = "team1"
    else:
        winner = "tie"

    match = {
        "team1": {"players": team1, "runs": first["runs"], "wickets": first["wickets"], "logs": first["logs"]},
        "team2": {"players": team2, "runs": second["runs"], "wickets": second["wickets"], "logs": second["logs"]},
        "winner": winner
    }

    # update matches count (simple)
    for p in team1 + team2:
        stats.setdefault(p, {"runs":0,"balls":0,"wickets":0,"matches":0})
        stats[p]["matches"] = stats[p].get("matches", 0) + 1

    history.append(match)
    save_history(history)
    save_stats(stats)

    return match
