import streamlit as st
import requests
import time
from pathlib import Path
import base64
import streamlit.components.v1 as components

API_URL = "http://localhost:8000/api/vehicle/latest"

st.set_page_config(page_title="Smart Student Pickup", layout="centered")

st.title("🚗 Smart Student Pickup")
st.caption("ระบบแสดงสถานะรถรับนักเรียนแบบเรียลไทม์")

# ===============================
# 🔓 Unlock audio (กดครั้งเดียว)
# ===============================
if "audio_unlocked" not in st.session_state:
    st.session_state.audio_unlocked = False

if not st.session_state.audio_unlocked:
    st.warning("🔊 กรุณากดปุ่มเพื่อเปิดระบบเสียง (กดครั้งเดียว)")
    if st.button("▶️ เริ่มระบบ"):
        st.session_state.audio_unlocked = True
        st.rerun()
    st.stop()

# ===============================
# init state
# ===============================
if "last_vehicle" not in st.session_state:
    st.session_state.last_vehicle = None

# ===============================
# fetch backend
# ===============================
try:
    res = requests.get(API_URL, timeout=2)
    data = res.json()
except Exception:
    st.error("❌ ไม่สามารถเชื่อมต่อ backend")
    time.sleep(2)
    st.rerun()

# ===============================
# UI
# ===============================
if data["status"] == "matched":
    vehicle_code = data["vehicle_code"]
    student = data["student"]

    st.success("✅ พบข้อมูลนักเรียน")

    col1, col2 = st.columns([1, 2])

    with col1:
        if student.get("photo_url"):
            st.image(student["photo_url"], width=150)
        else:
            st.info("ไม่มีรูปนักเรียน")

    with col2:
        st.markdown(f"**ชื่อ:** {student['name']}")
        st.markdown(f"**ชั้น:** {student['grade']}")
        st.markdown(f"**ห้อง:** {student['room']}")
        st.markdown(f"**รหัสรถ:** `{vehicle_code}`")

    # 🔊 เล่นเสียงเฉพาะรถใหม่
    if vehicle_code != st.session_state.last_vehicle:
        voice = student.get("voice_url")

        if voice and Path(voice).exists():
            audio_bytes = Path(voice).read_bytes()
            audio_b64 = base64.b64encode(audio_bytes).decode()

            audio_html = f"""
            <audio id="player" autoplay>
                <source src="data:audio/mp3;base64,{audio_b64}" type="audio/mp3">
            </audio>
            <script>
                let count = 0;
                const audio = document.getElementById("player");
                audio.onended = () => {{
                    count++;
                    if (count < 3) {{
                        audio.play();
                    }}
                }};
            </script>
            """

            components.html(audio_html, height=0)

        st.session_state.last_vehicle = vehicle_code

elif data["status"] == "not_found":
    st.warning("⚠️ รถไม่มีสิทธิ์รับนักเรียน")
    st.markdown(f"**รหัสรถ:** `{data['vehicle_code']}`")
    st.session_state.last_vehicle = None

else:
    st.info("⏳ รอรถเข้าพื้นที่...")

# ===============================
# refresh
# ===============================
time.sleep(2)
st.rerun()


# import streamlit as st
# import requests
# import time
# from pathlib import Path
# from playsound import playsound
# import streamlit.components.v1 as components

# API_URL = "http://localhost:8000/api/vehicle/latest"
# AUDIO_DIR = Path("audio")

# st.set_page_config(
#     page_title="Smart Student Pickup",
#     layout="centered"
# )

# st.title("🚗 Smart Student Pickup")
# st.caption("ระบบแสดงสถานะรถรับนักเรียนแบบเรียลไทม์")

# placeholder = st.empty()
# last_vehicle = None

# while True:
#     try:
#         res = requests.get(API_URL, timeout=2)
#         data = res.json()
#     except Exception:
#         st.error("❌ ไม่สามารถเชื่อมต่อ backend")
#         time.sleep(2)
#         continue

#     with placeholder.container():
#         if data["status"] == "matched":
#             vehicle_code = data["vehicle_code"]
#             student = data["student"]

#             st.success("✅ พบข้อมูลนักเรียน")

#             col1, col2 = st.columns([1, 2])

#             with col1:
#                 if student.get("photo_url"):
#                     st.image(student["photo_url"], width=150)
#                 else:
#                     st.info("ไม่มีรูปนักเรียน")
#             # with col1:
#             #     if data["student"]["photo_url"]:
#             #         st.image(data["student"]["photo_url"], width=150)
#             #     else:
#             #         st.info("ไม่มีรูปนักเรียน")

#             with col2:
#                 st.markdown(f"**ชื่อ:** {data['student']['name']}")
#                 st.markdown(f"**ชั้น:** {data['student']['grade']}")
#                 st.markdown(f"**ห้อง:** {data['student']['room']}")
#                 st.markdown(f"**รหัสรถ:** `{vehicle_code}`")

#             if vehicle_code != st.session_state.last_vehicle:
#                 voice = student.get("voice_url")

#                 if voice:
#                     audio_path = Path(voice)
#                     if audio_path.exists():
#                         audio_html = f"""
#                         <audio autoplay>
#                             <source src="file://{audio_path}" type="audio/mp3">
#                         </audio>
#                         """
#                         # เล่น 3 รอบ
#                         for _ in range(3):
#                             components.html(audio_html, height=0)
#                             time.sleep(1.2)

#                 st.session_state.last_vehicle = vehicle_code


#             # 🔊 เล่นเสียง (เฉพาะตอนรถใหม่)
#             # if vehicle_code != last_vehicle:
#             #     voice = student.get("voice_url")

#             #     if voice:
#             #         audio_path = Path(voice)
#             #         if audio_path.exists():
#             #             audio_bytes = audio_path.read_bytes()
#             #             for i in range(3):
#             #                 st.audio(
#             #                 audio_bytes,
#             #                 format="audio/mp3",
#             #                 autoplay=True
#             #             )
#             #             time.sleep(1.2)
#             #         else:
#             #             st.warning(f"❌ ไม่พบไฟล์เสียง: {audio_path}")

#             #     last_vehicle = vehicle_code

#             # if vehicle_code != last_vehicle:
#             #     voice = data["student"].get("voice_url")
#             #     if voice:
#             #         audio_path = AUDIO_DIR / voice
#             #         if audio_path.exists():
#             #             playsound(str(audio_path))
#             #     last_vehicle = vehicle_code

#         elif data["status"] == "not_found":
#             st.warning("⚠️ รถไม่มีสิทธิ์รับนักเรียน")
#             st.markdown(f"**รหัสรถ:** `{data['vehicle_code']}`")
#             last_vehicle = None

#         else:
#             st.info("⏳ รอรถเข้าพื้นที่...")

#     time.sleep(2)
