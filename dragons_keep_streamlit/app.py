from __future__ import annotations

import random
from pathlib import Path

import pandas as pd
import streamlit as st

st.set_page_config(page_title="Dragon's Keep: Trivia Quest", layout="wide")

TRACK_END = 20
ALLIANCE_SPACE = 10
COIN_SPACES = {3, 8, 14}
BRIDGE_SPACES = {5, 11, 17}
CHALLENGE_SPACES = {4, 9, 15}
CHARACTER_ICONS = ["🧙", "🛡️", "🧝", "🧛", "🧞", "🧌", "🦄", "🐺"]


def inject_styles() -> None:
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@500;700&family=Cardo:wght@400;700&display=swap');
        @import url('https://fonts.googleapis.com/icon?family=Material+Icons');
        @import url('https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined');

        :root {
            --dk-parchment: #f2ead6;
            --dk-ink: #2b2012;
            --dk-gold: #c89f4b;
            --dk-gold-soft: #e7cd8a;
            --dk-fog: rgba(255,255,255,.58);
            --dk-panel: rgba(23, 32, 58, .72);
            --dk-panel-2: rgba(14, 20, 40, .75);
            --dk-blue: #6cb7ff;
            --dk-purple: #9b8cff;
            --dk-pink: #ff8ccf;
            --dk-green: #60d7c7;
        }

        [data-testid="stAppViewContainer"] {
            background:
                radial-gradient(circle at 50% 0%, rgba(255,255,255,.22), transparent 50%),
                repeating-linear-gradient(90deg, rgba(60, 70, 90, 0.05) 0 1px, transparent 1px 14px),
                linear-gradient(180deg, #dde6ec 0%, #c8d8df 38%, #dce7de 100%) !important;
        }

        header[data-testid="stHeader"] {
            height: 0 !important;
            visibility: hidden !important;
        }

        [data-testid="stToolbar"],
        [data-testid="stHeaderActionElements"],
        [data-testid="stDecoration"],
        [data-testid="stStatusWidget"] {
            display: none !important;
        }

        .block-container {
            padding-top: 1.2rem;
            padding-bottom: 1.2rem;
        }

        .stApp, .stApp * {
            font-family: 'Cardo', Georgia, serif !important;
        }

        .stApp {
            color: var(--dk-ink);
        }

        span[class*="material-icons"],
        i[class*="material-icons"],
        span[class*="material-symbols"],
        i[class*="material-symbols"] {
            font-family: "Material Icons", "Material Symbols Outlined" !important;
            font-weight: normal !important;
            font-style: normal !important;
            color: inherit;
            text-transform: none !important;
            letter-spacing: normal !important;
            line-height: 1 !important;
            display: inline-block !important;
        }

        span.material-icons,
        span.material-symbols-outlined,
        span[class*="material-icons"],
        span[class*="material-symbols"] {
            display: none !important;
        }

        h1, h2, h3, h4, .stTitle {
            color: var(--dk-ink) !important;
            font-family: 'Cinzel', Georgia, serif !important;
            letter-spacing: .3px;
            text-shadow: 0 1px 0 rgba(255,255,255,.2);
        }

        h1::after {
            content: "";
            display: block;
            height: 3px;
            max-width: 520px;
            margin-top: 0.35rem;
            background: linear-gradient(90deg, transparent, rgba(200,159,75,.8), transparent);
            border-radius: 999px;
        }

        section[data-testid="stSidebar"] {
            background:
                linear-gradient(180deg, rgba(28,38,66,.92), rgba(16,22,42,.94)) !important;
            border-right: 1px solid rgba(200,159,75,.45);
        }

        section[data-testid="stSidebar"] * {
            color: #f4f0e8 !important;
        }

        .dk-card {
            background:
                linear-gradient(180deg, var(--dk-panel), var(--dk-panel-2)) !important;
            border: 1px solid rgba(231,205,138,.55) !important;
            border-radius: 14px;
            padding: .72rem .8rem;
            margin-bottom: 0.75rem;
            margin-left: 0.45rem;
            margin-right: 0.45rem;
            width: 190px;
            min-height: 220px;
            box-shadow:
                0 10px 24px rgba(0,0,0,.28),
                0 0 0 1px rgba(231,205,138,.18) inset;
            backdrop-filter: blur(2px);
        }

        .dk-card, .dk-card * {
            font-size: 0.78rem !important;
            line-height: 1.2 !important;
            color: #f4f0e8 !important;
        }

        .dk-card h4 {
            font-size: 0.95rem !important;
            margin: 0 0 0.35rem 0;
        }

        .dk-card-active {
            border: 2px solid rgba(250, 204, 21, 0.95) !important;
            box-shadow: 0 0 0 1px rgba(250, 204, 21, 0.42) inset, 0 0 16px rgba(250, 204, 21, .2);
        }

        .dk-card-active-green {
            border: 2px solid rgba(96, 215, 199, 0.95) !important;
            box-shadow: 0 0 0 1px rgba(96, 215, 199, .35) inset, 0 0 14px rgba(96, 215, 199, .2);
        }

        .dk-card-active-blue {
            border: 2px solid rgba(108, 183, 255, 0.95) !important;
            box-shadow: 0 0 0 1px rgba(108, 183, 255, .35) inset, 0 0 14px rgba(108, 183, 255, .2);
        }

        .dk-card-active-red {
            border: 2px solid rgba(255, 140, 207, 0.95) !important;
            box-shadow: 0 0 0 1px rgba(255, 140, 207, .35) inset, 0 0 14px rgba(255, 140, 207, .2);
        }

        .quest-caption {
            font-size: 0.92rem;
            color: #efe6d0 !important;
            background: rgba(34, 46, 78, .55);
            border: 1px solid rgba(231,205,138,.35);
            border-radius: 10px;
            padding: .35rem .55rem;
            margin: .2rem 0 .55rem 0;
        }

        .stButton > button {
            border-radius: 12px !important;
            border: 1px solid rgba(231,205,138,.7) !important;
            color: #fff3d6 !important;
            background:
                linear-gradient(180deg, rgba(83,95,142,.85), rgba(38,52,93,.9)) !important;
            font-family: 'Cinzel', serif !important;
            font-weight: 700 !important;
            box-shadow: 0 3px 10px rgba(0,0,0,.25);
        }

        .stButton > button:hover {
            border-color: #f6dd9b !important;
            box-shadow: 0 0 0 1px rgba(246,221,155,.45), 0 0 16px rgba(246,221,155,.24);
        }

        .stTextInput input,
        .stSelectbox div[data-baseweb="select"] > div,
        .stNumberInput input {
            border-radius: 10px !important;
            border: 1px solid rgba(231,205,138,.65) !important;
            background: rgba(20,29,54,.76) !important;
            color: #fff4dd !important;
        }

        label, .stRadio div[role="radiogroup"] label {
            color: var(--dk-ink) !important;
        }

        [data-testid="stAppViewContainer"] .stRadio * {
            color: var(--dk-ink) !important;
        }

        div[data-testid="stImage"] img {
            border: 1px solid rgba(231,205,138, 0.58);
            border-radius: 16px;
            box-shadow:
                0 10px 24px rgba(10, 15, 30, 0.28),
                0 0 0 1px rgba(231,205,138, 0.16) inset;
        }

        .stExpander {
            border: 1px solid rgba(231,205,138,.32) !important;
            border-radius: 12px !important;
            background: rgba(26, 36, 63, .55) !important;
        }

        .stExpander * {
            color: #f4f0e8 !important;
        }

        .dk-card-foot {
            font-size: 0.82rem;
            color: #cbd5e1;
            margin-top: 0.35rem;
            opacity: 0.92;
        }

        .dk-age-box {
            background: rgba(30, 41, 59, 0.52);
            border: 1px solid rgba(251, 191, 36, 0.45);
            border-radius: 12px;
            padding: 0.75rem 0.8rem;
            margin-top: 0.5rem;
            margin-bottom: 0.6rem;
            box-shadow: 0 0 0 1px rgba(251, 191, 36, 0.15) inset;
        }
        .dk-age-box-title {
            font-family: 'Cinzel', Georgia, serif;
            color: #fde68a !important;
            margin-bottom: 0.35rem;
            font-size: 0.96rem;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_rules_sidebar() -> None:
    st.sidebar.title("📜 Rules")
    st.sidebar.markdown(
        """
**Goal**
- Reach Dragon's Keep and win.

**Turn**
1. (Optional) Attempt steal
2. Answer your path question
3. Correct = move +1 and gain +2 coins
4. Resolve landed space

**Spaces**
- Coin: +5 coins or +1 shield (max 2)
- Bridge: pay 2 coins or hard question
- Challenge: answer +1 difficulty for +2 extra coins
- Alliance: optional partner challenge, both +1 difficulty, both correct = +2 each

**Steal / Chancla**
- Use a steal token to target a player
- Target shield blocks steal
- Failed steal triggers chancla penalty

**Streak Bonus**
- 5 correct in a row: +1 steal token or +1 shield

**Dragon's Keep**
- Pay 6 coins to win OR
- Final hard question (miss = move back 2)
        """
    )


def find_file(filename: str) -> Path:
    here = Path(__file__).resolve().parent
    candidates = [here / filename, here.parent / filename]
    for path in candidates:
        if path.exists():
            return path
    raise FileNotFoundError(f"Could not find {filename}. Checked: {candidates}")


@st.cache_data
def load_questions() -> pd.DataFrame:
    csv_path = find_file("questions_streamlit.csv")
    df = pd.read_csv(csv_path)
    df["difficulty"] = df["difficulty"].astype(str).str.strip().str.lower()
    return df


def init_state() -> None:
    defaults = {
        "started": False,
        "players": [],
        "turn_index": 0,
        "phase": "setup",
        "current_question": None,
        "post_streak_phase": None,
        "alliance_target_index": None,
        "alliance_q_current": None,
        "alliance_q_target": None,
        "alliance_current_correct": None,
        "winner": None,
        "used_question_ids": set(),
        "log": [],
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def get_next_difficulty(difficulty: str) -> str:
    if difficulty == "green":
        return "blue"
    return "red"


def draw_question(df: pd.DataFrame, difficulty: str) -> dict:
    used_ids = st.session_state.used_question_ids
    pool = df[(df["difficulty"] == difficulty) & (~df["id"].isin(list(used_ids)))]

    if pool.empty:
        pool = df[df["difficulty"] == difficulty]
        for q_id in pool["id"].tolist():
            if q_id in used_ids:
                used_ids.remove(q_id)

    row = pool.sample(1, random_state=random.randint(1, 1_000_000)).iloc[0]
    return row.to_dict()


def space_type(position: int) -> str | None:
    if position == ALLIANCE_SPACE:
        return "alliance"
    if position in COIN_SPACES:
        return "coin"
    if position in BRIDGE_SPACES:
        return "bridge"
    if position in CHALLENGE_SPACES:
        return "challenge"
    return None


def current_player() -> dict:
    return st.session_state.players[st.session_state.turn_index]


def player_by_index(index: int) -> dict:
    return st.session_state.players[index]


def add_log(message: str) -> None:
    st.session_state.log.insert(0, message)
    st.session_state.log = st.session_state.log[:18]


def notify(message: str, icon: str = "✨") -> None:
    st.toast(message, icon=icon)


def mark_question_used(question: dict) -> None:
    st.session_state.used_question_ids.add(int(question["id"]))


def start_main_question(df: pd.DataFrame) -> None:
    player = current_player()
    st.session_state.current_question = draw_question(df, player["path"])
    st.session_state.phase = "main_question"


def maybe_trigger_streak_reward(player: dict) -> bool:
    if player["streak"] < 5:
        return False
    st.session_state.phase = "streak_reward"
    return True


def end_turn() -> None:
    st.session_state.current_question = None
    st.session_state.post_streak_phase = None
    st.session_state.alliance_target_index = None
    st.session_state.alliance_q_current = None
    st.session_state.alliance_q_target = None
    st.session_state.alliance_current_correct = None
    st.session_state.turn_index = (st.session_state.turn_index + 1) % len(st.session_state.players)
    st.session_state.phase = "turn_start"


def render_board() -> None:
    board_path = find_file("board.png")
    st.image(str(board_path), width=620)


def render_player_card(
    player: dict,
    idx: int,
    active_idx: int,
    can_attempt_steal: bool,
    active_player: dict,
) -> None:
    if idx == active_idx:
        path = str(player.get("path", "blue")).lower()
        active_class = f" dk-card-active-{path}" if path in {"green", "blue", "red"} else " dk-card-active"
    else:
        active_class = ""
    chancla_marker = "<div>🩴 <b>Sandal Mark</b></div>" if player.get("chancla", False) else ""
    icon = player.get("character_icon", CHARACTER_ICONS[idx % len(CHARACTER_ICONS)])

    st.markdown(
        f"<div class='dk-card{active_class}'><h4>{icon} {player['name']}</h4>"
        f"<div>Path: <b>{player['path'].title()}</b></div>"
        f"<div>🪙 Coins: <b>{player['coins']}</b></div>"
        f"<div>✨ Spells:</div>"
        f"<div>🥷 Pocket Pillage: <b>{player['steal_tokens']}</b></div>"
        f"<div>🛡️ Eye of Warning: <b>{player['shields']}</b></div>"
        f"<div>✅ Streak: <b>{player['streak']}</b></div>"
        f"<div class='dk-card-foot'>🪨 Path Position: <b>{player['pos']}/{TRACK_END}</b></div>"
        f"{chancla_marker}"
        "</div>",
        unsafe_allow_html=True,
    )

    if can_attempt_steal and idx != active_idx:
        if st.button(f"Cast Pocket Pillage → {player['name']}", key=f"card_steal_plain_{idx}"):
            handle_steal_action(active_player, player, False)
            st.rerun()
        if player["shields"] > 0:
            if st.button(
                f"Use Eye of Warning (defense) vs {player['name']}",
                key=f"card_steal_shield_{idx}",
            ):
                handle_steal_action(active_player, player, True)
                st.rerun()


def render_player_status(df: pd.DataFrame) -> None:
    phase = st.session_state.phase
    active_idx = st.session_state.turn_index
    active_player = current_player()
    can_attempt_steal = (
        phase == "turn_start"
        and active_player["steal_tokens"] > 0
        and len(st.session_state.players) > 1
    )

    left_col, center_col, right_col = st.columns([1.35, 2.3, 1.35], gap="large")

    all_players = st.session_state.players
    total = len(all_players)
    left_indices: list[int] = []
    right_indices: list[int] = []
    bottom_indices: list[int] = []

    if total == 1:
        bottom_indices = [0]
    elif total == 2:
        left_indices = [0]
        right_indices = [1]
    elif total == 3:
        left_indices = [0]
        right_indices = [1]
        bottom_indices = [2]
    elif total == 4:
        left_indices = [0, 2]
        right_indices = [1, 3]
    else:
        left_indices = [0, 2]
        right_indices = [1, 3]
        bottom_indices = list(range(4, total))

    left_players = [(idx, all_players[idx]) for idx in left_indices]
    right_players = [(idx, all_players[idx]) for idx in right_indices]
    bottom_players = [(idx, all_players[idx]) for idx in bottom_indices]

    with left_col:
        st.markdown("<div style='height:13rem;'></div>", unsafe_allow_html=True)
        for idx, player in left_players:
            render_player_card(player, idx, active_idx, can_attempt_steal, active_player)

    with center_col:
        with st.container():
            render_turn(df)
        latest = st.session_state.log[0] if st.session_state.log else ""
        if latest:
            st.markdown(f"<div class='quest-caption'>{latest}</div>", unsafe_allow_html=True)
        render_board()

    with right_col:
        st.markdown("<div style='height:13rem;'></div>", unsafe_allow_html=True)
        for idx, player in right_players:
            render_player_card(player, idx, active_idx, can_attempt_steal, active_player)

    if bottom_players:
        st.markdown("<div style='margin-top:0.8rem;'></div>", unsafe_allow_html=True)
        bottom_cols = st.columns(len(bottom_players), gap="medium")
        for slot, (idx, player) in enumerate(bottom_players):
            with bottom_cols[slot]:
                render_player_card(player, idx, active_idx, can_attempt_steal, active_player)

def render_setup() -> None:
    st.title("🐉 Dragon's Keep")

    player_count = int(
        st.number_input("Select Player Amount", min_value=1, max_value=6, value=2, step=1)
    )
    entries = []
    for i in range(player_count):
        c1, c2 = st.columns([2, 1])
        with c1:
            name = st.text_input(
                f"Player {i + 1} Name",
                value=f"Player {i + 1}",
                key=f"setup_name_{i}",
            )
        with c2:
            path = st.selectbox(
                "Select Difficulty",
                options=["green", "blue", "red"],
                format_func=lambda value: value.title(),
                key=f"setup_path_{i}",
            )
        entries.append((name, path))

    st.markdown(
        """
        <div class='dk-age-box'>
            <div class='dk-age-box-title'>Recommended Age Ranges</div>
            <div>🟢 Green Difficulty: Ages 5–7</div>
            <div>🔵 Blue Difficulty: Ages 8–12</div>
            <div>🔴 Red Difficulty: Ages 13+</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    start = st.button("Start Game")

    if start:
        players = []
        for name, path in entries:
            clean_name = name.strip() or "Player"
            players.append(
                {
                    "name": clean_name,
                    "path": path,
                    "character_icon": CHARACTER_ICONS[len(players) % len(CHARACTER_ICONS)],
                    "pos": 0,
                    "coins": 0,
                    "steal_tokens": 1,
                    "shields": 0,
                    "streak": 0,
                    "chancla": False,
                }
            )

        st.session_state.players = players
        st.session_state.started = True
        st.session_state.phase = "turn_start"
        st.session_state.log = []
        st.rerun()

def render_question(question: dict, key_prefix: str) -> str:
    st.markdown(f"### {question['question']}")
    option = st.radio(
        "Pick an answer",
        options=["A", "B", "C"],
        format_func=lambda letter: f"{letter}) {question[letter]}",
        key=f"{key_prefix}_answer",
        horizontal=False,
    )
    return option


def handle_steal_action(thief: dict, target: dict, target_uses_shield: bool) -> None:
    thief["steal_tokens"] -= 1

    if target_uses_shield and target["shields"] > 0:
        target["shields"] -= 1
        thief["chancla"] = True
        notify("A ward repels the theft.", "🛡️")
        add_log(
            f"{thief['name']} reached for {target['name']}'s coin, but a ward turned them back."
        )
        st.session_state.phase = "ask_main_question"
        return

    roll = random.randint(1, 6)
    if roll >= 4:
        stolen = min(3, target["coins"])
        target["coins"] -= stolen
        thief["coins"] += stolen
        notify(f"Pillage succeeds: +{stolen} coin(s).", "🥷")
        add_log(
            f"{thief['name']} rolled {roll} and lifted {stolen} coin(s) from {target['name']}."
        )
    else:
        thief["coins"] = max(0, thief["coins"] - 2)
        target["coins"] += 1
        thief["chancla"] = True
        notify("Chancla! The theft is cursed.", "🩴")
        add_log(
            f"{thief['name']} rolled {roll} — CHANCLA! -2 coins to thief, +1 coin to target."
        )

    st.session_state.phase = "ask_main_question"


def handle_post_main_move(df: pd.DataFrame) -> None:
    player = current_player()

    if player["pos"] >= TRACK_END:
        notify("Dragon's Keep is in sight!", "🐲")
        st.session_state.phase = "dragon_choice"
        return

    tile = space_type(player["pos"])
    if tile is None:
        st.session_state.phase = "turn_end"
        return

    if tile == "coin":
        notify("You find a coin trove.", "🪙")
    elif tile == "bridge":
        notify("A bridge toll bars the way.", "🌉")
    elif tile == "challenge":
        notify("A trial rises before you.", "⚠️")
    elif tile == "alliance":
        notify("A pact may be forged.", "🤝")

    st.session_state.phase = f"space_{tile}"


def render_turn(df: pd.DataFrame) -> None:
    player = current_player()

    phase = st.session_state.phase

    if phase == "turn_start":
        if player.get("chancla", False):
            player["chancla"] = False
        if st.button("Continue Quest"):
            st.session_state.phase = "ask_main_question"
            st.rerun()

    elif phase == "ask_main_question":
        start_main_question(df)
        st.rerun()

    elif phase == "main_question":
        question = st.session_state.current_question
        expected_difficulty = player["path"]
        if question["difficulty"] != expected_difficulty:
            question = draw_question(df, expected_difficulty)
            st.session_state.current_question = question

        answer = render_question(question, "main")

        if st.button("Cast Your Answer"):
            mark_question_used(question)
            correct = answer == question["answer"]

            if correct:
                player["pos"] = min(TRACK_END, player["pos"] + 1)
                player["coins"] += 2
                player["streak"] += 1
                notify("Right rune! +2 coins and advance 1.", "✅")
                add_log(
                    f"✅ {player['name']} speaks the right rune and strides onward."
                )

                if maybe_trigger_streak_reward(player):
                    st.session_state.post_streak_phase = "post_main_move"
                    st.rerun()
                handle_post_main_move(df)
            else:
                player["streak"] = 0
                notify("The spell fizzles. No advance.", "❌")
                add_log(f"❌ {player['name']}'s answer falters; the path holds fast.")
                st.session_state.phase = "turn_end"

            st.rerun()

    elif phase == "streak_reward":
        st.subheader("🔥 Streak Bonus")
        st.write("5 correct in a row! Choose one reward (max 2 each).")

        can_token = player["steal_tokens"] < 2
        can_shield = player["shields"] < 2

        if not can_token and not can_shield:
            st.info("Your satchel is full: max Steal Tokens and Shields reached.")
            player["streak"] = 0
            next_phase = st.session_state.post_streak_phase
            st.session_state.post_streak_phase = None
            st.session_state.phase = "turn_end"
            st.rerun()

        c1, c2 = st.columns(2)
        if c1.button("+1 Steal Token", disabled=not can_token):
            player["steal_tokens"] += 1
            player["streak"] = 0
            add_log(f"{player['name']} earned a streak reward: +1 Steal Token.")
            next_phase = st.session_state.post_streak_phase
            st.session_state.post_streak_phase = None
            if next_phase == "post_main_move":
                handle_post_main_move(df)
            else:
                st.session_state.phase = "turn_end"
            st.rerun()

        if c2.button("+1 Shield", disabled=not can_shield):
            player["shields"] += 1
            player["streak"] = 0
            add_log(f"{player['name']} earned a streak reward: +1 Shield.")
            next_phase = st.session_state.post_streak_phase
            st.session_state.post_streak_phase = None
            if next_phase == "post_main_move":
                handle_post_main_move(df)
            else:
                st.session_state.phase = "turn_end"
            st.rerun()

    elif phase == "space_coin":
        st.subheader("🪙 Coin Space")
        st.write("Choose ONE: +5 coins OR +1 shield (max 2 shields).")
        c1, c2 = st.columns(2)
        if c1.button("Take +5 Coins"):
            player["coins"] += 5
            add_log(f"{player['name']} claimed 5 coins from the trove.")
            st.session_state.phase = "turn_end"
            st.rerun()
        if c2.button("Take +1 Shield", disabled=player["shields"] >= 2):
            player["shields"] += 1
            add_log(f"{player['name']} raised a shield from the trove.")
            st.session_state.phase = "turn_end"
            st.rerun()

    elif phase == "space_bridge":
        st.subheader("🌉 Bridge Trap")
        st.write("Choose ONE: pay 2 coins, or answer a Hard question.")
        c1, c2 = st.columns(2)
        if c1.button("Pay 2 Coins", disabled=player["coins"] < 2):
            player["coins"] -= 2
            add_log(f"{player['name']} paid the bridge toll (2 coins).")
            st.session_state.phase = "turn_end"
            st.rerun()
        if c2.button("Answer Hard Question"):
            st.session_state.current_question = draw_question(df, "red")
            st.session_state.phase = "bridge_hard_question"
            st.rerun()

        if player["coins"] < 2:
            st.caption("Too few coins for the toll; face the hard question.")

    elif phase == "bridge_hard_question":
        st.subheader("Bridge Hard Question")
        question = st.session_state.current_question
        answer = render_question(question, "bridge")
        if st.button("Submit Bridge Answer"):
            mark_question_used(question)
            if answer != question["answer"]:
                player["coins"] = max(0, player["coins"] - 2)
                add_log(f"{player['name']} missed the bridge riddle and lost 2 coins.")
            else:
                add_log(f"{player['name']} cleared the bridge with a true hard answer.")
            st.session_state.phase = "turn_end"
            st.rerun()

    elif phase == "space_challenge":
        st.subheader("⚠️ Challenge Space")
        higher = get_next_difficulty(player["path"])
        st.write(f"Answer one {higher.title()} question for coin bonus (+4 total instead of +2).")
        c1, c2 = st.columns(2)
        if c1.button("Take Challenge"):
            st.session_state.current_question = draw_question(df, higher)
            st.session_state.phase = "challenge_question"
            st.rerun()
        if c2.button("Skip Challenge"):
            add_log(f"{player['name']} passed the trial without risk.")
            st.session_state.phase = "turn_end"
            st.rerun()

    elif phase == "challenge_question":
        st.subheader("Challenge Question")
        question = st.session_state.current_question
        answer = render_question(question, "challenge")
        if st.button("Submit Challenge Answer"):
            mark_question_used(question)
            if answer == question["answer"]:
                player["coins"] += 2
                notify("Trial won! Bonus +2 coins.", "⚔️")
                add_log(f"{player['name']} won the trial's boon (+2 extra, +4 total this turn).")
            else:
                notify("Trial failed. No boon.", "❌")
                add_log(f"{player['name']} missed the trial's boon. No extra coins.")
            st.session_state.phase = "turn_end"
            st.rerun()

    elif phase == "space_alliance":
        st.subheader("🤝 Alliance Space")
        st.write("Choose a teammate to attempt Alliance challenge, or skip this space.")
        options = [
            idx for idx in range(len(st.session_state.players)) if idx != st.session_state.turn_index
        ]
        target_idx = st.selectbox(
            "Choose an alliance partner",
            options=options,
            format_func=lambda idx: player_by_index(idx)["name"],
        )
        c1, c2 = st.columns(2)
        if c1.button("Start Alliance Challenge"):
            target = player_by_index(target_idx)
            st.session_state.alliance_target_index = target_idx
            current_alliance_difficulty = get_next_difficulty(player["path"])
            target_alliance_difficulty = get_next_difficulty(target["path"])
            st.session_state.alliance_q_current = draw_question(df, current_alliance_difficulty)
            st.session_state.alliance_q_target = draw_question(df, target_alliance_difficulty)
            st.session_state.phase = "alliance_q_current"
            st.rerun()
        if c2.button("Skip Alliance"):
            add_log(f"{player['name']} declined the pact.")
            st.session_state.phase = "turn_end"
            st.rerun()

    elif phase == "alliance_q_current":
        st.subheader("Alliance Question 1")
        question = st.session_state.alliance_q_current
        st.write(f"For: **{player['name']}**")
        answer = render_question(question, "ally_curr")
        if st.button("Submit Player 1 Answer"):
            mark_question_used(question)
            st.session_state.alliance_current_correct = answer == question["answer"]
            st.session_state.phase = "alliance_q_target"
            st.rerun()

    elif phase == "alliance_q_target":
        target = player_by_index(st.session_state.alliance_target_index)
        st.subheader("Alliance Question 2")
        question = st.session_state.alliance_q_target
        st.write(f"For: **{target['name']}**")
        answer = render_question(question, "ally_tgt")
        if st.button("Submit Player 2 Answer"):
            mark_question_used(question)
            target_correct = answer == question["answer"]
            current_correct = bool(st.session_state.alliance_current_correct)
            if current_correct and target_correct:
                player["coins"] += 2
                target["coins"] += 2
                add_log(
                    f"Alliance binds: {player['name']} and {target['name']} each gain +2 coins."
                )
            else:
                add_log(
                    f"Alliance falters: {'both missed' if not current_correct and not target_correct else 'one answer failed'}; no boon."
                )
            st.session_state.phase = "turn_end"
            st.rerun()

    elif phase == "dragon_choice":
        st.subheader("🐲 Dragon's Keep")
        st.write("Choose: pay 6 coins to win, or answer a final Hard question.")
        c1, c2 = st.columns(2)
        if c1.button("Pay 6 Coins to Win", disabled=player["coins"] < 6):
            player["coins"] -= 6
            st.session_state.winner = player["name"]
            st.session_state.phase = "game_over"
            add_log(f"{player['name']} paid 6 coins and claimed the Keep!")
            st.rerun()
        if c2.button("Answer Final Hard Question"):
            st.session_state.current_question = draw_question(df, "red")
            st.session_state.phase = "dragon_question"
            st.rerun()

    elif phase == "dragon_question":
        st.subheader("Final Hard Question")
        question = st.session_state.current_question
        answer = render_question(question, "dragon")
        if st.button("Submit Final Answer"):
            mark_question_used(question)
            if answer == question["answer"]:
                st.session_state.winner = player["name"]
                st.session_state.phase = "game_over"
                add_log(f"{player['name']} spoke the final rune and won!")
            else:
                player["pos"] = max(0, player["pos"] - 2)
                add_log(f"{player['name']} missed the final rune and fell back 2 spaces.")
                st.session_state.phase = "turn_end"
            st.rerun()

    elif phase == "turn_end":
        end_turn()
        st.rerun()


def render_game_over() -> None:
    st.balloons()
    st.success(f"🏆 Winner: {st.session_state.winner}")
    if st.button("Start New Game"):
        for key in list(st.session_state.keys()):
            del st.session_state[key]
        st.rerun()


def main() -> None:
    inject_styles()
    render_rules_sidebar()
    init_state()
    df = load_questions()

    if not st.session_state.started:
        render_setup()
        return

    st.title("🐉 Dragon's Keep")

    if st.session_state.phase == "game_over" or st.session_state.winner:
        render_game_over()
        return

    render_player_status(df)

    st.markdown("<div style='height: 0.55rem;'></div>", unsafe_allow_html=True)
    st.subheader("Quest Log")
    if not st.session_state.log:
        st.write("No player actions yet.")
    else:
        for item in st.session_state.log:
            st.write(f"• {item}")


if __name__ == "__main__":
    main()
