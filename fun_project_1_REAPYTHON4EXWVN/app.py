import streamlit as st
import random
import os

st.set_page_config(page_title="Quiz Rekomendasi Film", page_icon="🎬")
st.title("🎥 Quiz Rekomendasi Film")

# --- Pertanyaan ---
mood = st.radio("1. Mood kamu sekarang apa?", ["Santai", "Pengen mikir", "Cari tegang"])
setting = st.radio("2. Kamu nonton bareng siapa?", ["Sendiri", "Bareng teman", "Bareng pasangan"])
fav_genre = st.radio("3. Genre favoritmu apa?", ["Comedy", "Action", "Sci-Fi", "Romance", "Horror"])

# --- Skor awal ---
scores = {"Comedy": 0, "Action": 0, "Sci-Fi": 0, "Romance": 0, "Horror": 0}

# --- Mood scoring ---
if mood == "Santai":
    scores["Comedy"] += 1
    scores["Romance"] += 1
elif mood == "Pengen mikir":
    scores["Sci-Fi"] += 1
elif mood == "Cari tegang":
    scores["Action"] += 1
    scores["Horror"] += 1

# --- Setting scoring ---
if setting == "Sendiri":
    scores["Sci-Fi"] += 1
    scores["Horror"] += 1
elif setting == "Bareng teman":
    scores["Comedy"] += 1
    scores["Action"] += 1
elif setting == "Bareng pasangan":
    scores["Romance"] += 1

# --- Favorit genre (bonus besar) ---
scores[fav_genre] += 2

# --- Daftar film dengan poster ---
film_dict = {
    "Comedy": [
        ("Rush Hour", "images/rushhour.jpeg"),
        ("Yes Man", "images/yesman.jpg"),
        ("Mr Beans Holiday", "images/mrbean.jpg")
    ],
    "Action": [
        ("John Wick", "images/johnwick.jpg"),
        ("Guardians Of The Galaxy", "images/guardians.jpg"),
        ("Die Hard", "images/diehard.jpeg")
    ],
    "Sci-Fi": [
        ("Interstellar", "images/interstellar.jpg"),
        ("Inception", "images/inception.jpg"),
        ("Alien", "images/Alien.jpeg")
    ],
    "Romance": [
        ("La La Land", "images/lalaland.jpg"),
        ("The Notebook", "images/thenotebook.jpeg"),
        ("500 Days of Summer", "images/500daysofsummer.jpeg")
    ],
    "Horror": [
        ("The Conjuring", "images/theconjuring.jpg"),
        ("Insidious", "images/insidious.jpg"),
        ("The Others", "images/theothers.jpg")
    ]
}

# --- Hasil ---
if st.button("🎬 Lihat Rekomendasi"):
    best_genre = max(scores, key=scores.get)
    title, poster_path = random.choice(film_dict[best_genre])

    st.success(f"🎥 Film yang direkomendasikan untukmu adalah: **{title}**")
    
    if os.path.exists(poster_path):
        st.image(poster_path, caption=title, width=500)
    else:
        st.warning(f"Poster untuk '{title}' tidak tersedia di folder images/.")
