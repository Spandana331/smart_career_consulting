career_quotes = {
    "AI Engineer": "The future is now. Keep building intelligent solutions! 🤖",
    "Doctor": "Healing is a calling. Your care makes the world better. 🩺",
    "Artist": "Creativity takes courage. Let your art speak. 🎨",
    "Teacher": "You shape minds and futures. Keep inspiring. 📚",
    "Software Developer": "Code is poetry. Build something amazing. 💻",
    "Pharmacist": "Precision and care—your work saves lives. 💊",
    "Therapist": "Listening heals. Your empathy is powerful. 🧠",
    "Graphic Designer": "Design is intelligence made visible. 🎨",
    "Engineer": "Solve problems, build dreams. 🔧",
    "Nurse": "Compassion in action. You're a hero every day. ❤️",
    "Counselor": "Guidance and support—your words matter. 🗣️",
    "Trainer": "Empower others to grow. You're a catalyst for change. 🏋️",
    "Animator": "Bring imagination to life. Your stories move hearts. 🎬",
    "Data Scientist": "Find the truth in data. Your insights drive progress. 📊",
    "Professor": "Knowledge is your legacy. Keep sharing wisdom. 🎓",
    "Designer": "Style meets function. Your vision shapes the world. 🖌️"
}

career_music_links = {
    "AI Engineer": "https://www.youtube.com/watch?v=ZbZSe6N_BXs",
    "Doctor": "https://www.youtube.com/watch?v=2OEL4P1Rz04",
    "Artist": "https://www.youtube.com/watch?v=KxGRhd_iWuE",
    "Teacher": "https://www.youtube.com/watch?v=5qap5aO4i9A",
    "Software Developer": "https://www.youtube.com/watch?v=GxE4EqWZ5Yw",
    "Pharmacist": "https://www.youtube.com/watch?v=VYOjWnS4cMY",
    "Therapist": "https://www.youtube.com/watch?v=DWcJFNfaw9c",
    "Graphic Designer": "https://www.youtube.com/watch?v=VbfpW0pbvaU",
    "Engineer": "https://www.youtube.com/watch?v=3JZ_D3ELwOQ",
    "Nurse": "https://www.youtube.com/watch?v=RgKAFK5djSk",
    "Counselor": "https://www.youtube.com/watch?v=ktvTqknDobU",
    "Trainer": "https://www.youtube.com/watch?v=2vjPBrBU-TM",
    "Animator": "https://www.youtube.com/watch?v=OPf0YbXqDm0",
    "Data Scientist": "https://www.youtube.com/watch?v=60ItHLz5WEA",
    "Professor": "https://www.youtube.com/watch?v=JGwWNGJdvx8",
    "Designer": "https://www.youtube.com/watch?v=YQHsXMglC9A"
}
def get_career_quote(career):
    return career_quotes.get(career, "Keep learning and growing. 🌱")

def get_career_music_link(career):
    return career_music_links.get(career, "https://www.youtube.com/watch?v=5qap5aO4i9A")