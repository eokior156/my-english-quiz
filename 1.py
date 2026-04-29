import streamlit as st
import random
from google import genai


# --- 1. 設定 AI Client ---
@st.cache_resource
def get_ai_client():
    # 確保你在 Streamlit 的 .streamlit/secrets.toml 中有設定 GEMINI_API_KEY
    return genai.Client(api_key=st.secrets["GEMINI_API_KEY"])


client = get_ai_client()

# --- 2. 題庫定義 (合併整理) ---
question_bank = [
    {"en": "She has been working here for five years.", "correct": "她已經在這裡工作五年了。", "options": ["她正在這裡工作五年。", "她已經在這裡工作五年了。", "她想在這裡工作五年。"]},
    {"en": "I would like to have a cup of coffee.", "correct": "我想要一杯咖啡。", "options": ["我剛喝了一杯咖啡。", "我想要一杯咖啡。", "我有一杯咖啡。"]},
    {"en": "He is running in the park.", "correct": "他正在公園跑步。", "options": ["他跑進公園。", "他正在公園跑步。", "他跑出公園。"]},
    {"en": "They went to the cinema last night.", "correct": "他們昨晚去了電影院。", "options": ["他們今晚去電影院。", "他們昨晚去了電影院。", "他們要去電影院。"]},
    {"en": "If it rains tomorrow, we will stay home.", "correct": "如果明天下雨，我們就待在家。", "options": ["如果明天雨停，我們就出門。", "如果明天不下雨，我們就待在家。", "如果明天下雨，我們就待在家。"]},
    {"en": "I have finished my homework.", "correct": "我已經完成作業了。", "options": ["我還沒寫作業。", "我正在寫作業。", "我已經完成作業了。"]},
    {"en": "She can speak three languages.", "correct": "她會說三種語言。", "options": ["她只會說一種語言。", "她會說三種語言。", "她正在學三種語言。"]},
    {"en": "We should respect each other.", "correct": "我們應該互相尊重。", "options": ["我們應該互相幫忙。", "我們應該互相尊重。", "我們應該互相爭吵。"]},
    {"en": "He likes to read books in his free time.", "correct": "他喜歡在空閒時間讀書。", "options": ["他喜歡在空閒時間運動。", "他喜歡在空閒時間讀書。", "他喜歡在工作時間讀書。"]},
    {"en": "It is important to drink water every day.", "correct": "每天喝水很重要。", "options": ["每天喝咖啡很重要。", "每天運動很重要。", "每天喝水很重要。"]},
    {"en": "They are studying for the exam.", "correct": "他們正在為考試讀書。", "options": ["他們正在準備考試。", "他們正在為考試讀書。", "他們剛考完試。"]},
    {"en": "Please turn off the lights when you leave.", "correct": "離開時請關燈。", "options": ["離開時請開燈。", "進入時請關燈。", "離開時請關燈。"]},
    {"en": "I am looking forward to meeting you.", "correct": "我很期待見到你。", "options": ["我不期待見到你。", "我很期待見到你。", "我很想見到你。"]},
    {"en": "The weather is very beautiful today.", "correct": "今天天氣很好。", "options": ["今天天氣很差。", "今天天氣很好。", "今天天氣很冷。"]},
    {"en": "Do you want to play games?", "correct": "你想玩遊戲嗎？", "options": ["你想讀書嗎？", "你想玩遊戲嗎？", "你喜歡看書嗎？"]},
    {"en": "He bought a new car yesterday.", "correct": "他昨天買了一輛新車。", "options": ["他昨天賣了一輛新車。", "他今天買了一輛新車。", "他昨天買了一輛新車。"]},
    {"en": "She is a talented musician.", "correct": "她是一位有才華的音樂家。", "options": ["她是一位有才華的畫家。", "她是一位有才華的音樂家。", "她是一位有才華的老師。"]},
    {"en": "We must follow the rules.", "correct": "我們必須遵守規則。", "options": ["我們必須創造規則。", "我們必須違反規則。", "我們必須遵守規則。"]},
    {"en": "The cat is sleeping on the sofa.", "correct": "貓正在沙發上睡覺。", "options": ["狗正在沙發上睡覺。", "貓正在椅子上睡覺。", "貓正在沙發上睡覺。"]},
    {"en": "Learning English is fun.", "correct": "學英文很有趣。", "options": ["學英文很無聊。", "學英文很有趣。", "學英文很難。"]},
    {"en": "He went to Tokyo last summer.", "correct": "他去年夏天去了東京。", "options": ["他今年夏天去了東京。", "他去年夏天去了大阪。", "他去年夏天去了東京。"]},
    {"en": "Can you help me with this?", "correct": "你能幫我這個忙嗎？", "options": ["你能幫我拿這個嗎？", "你能幫我這個忙嗎？", "你能教我這個嗎？"]},
    {"en": "I enjoy cooking dinner.", "correct": "我喜歡做晚餐。", "options": ["我喜歡吃晚餐。", "我喜歡做晚餐。", "我喜歡買晚餐。"]},
    {"en": "The train leaves at eight o'clock.", "correct": "火車八點出發。", "options": ["火車八點到達。", "火車八點出發。", "火車七點出發。"]},
    {"en": "She works as a doctor.", "correct": "她是一位醫生。", "options": ["她是一位護士。", "她是一位老師。", "她是一位醫生。"]},
    {"en": "Keep going, you are doing great.", "correct": "繼續努力，你做得很好。", "options": ["停下來，你做得很糟。", "繼續努力，你做得很好。", "加油，你快不行了。"]},
    {"en": "How much does this cost?", "correct": "這個多少錢？", "options": ["這個怎麼賣？", "這個多少錢？", "這個在哪裡買？"]},
    {"en": "I need to go to the bank.", "correct": "我需要去銀行。", "options": ["我需要去商店。", "我需要去銀行。", "我需要去學校。"]},
    {"en": "He is my best friend.", "correct": "他是我的好朋友。", "options": ["他是我的老師。", "他是我的兄弟。", "他是我的好朋友。"]},
    {"en": "Don't forget your umbrella.", "correct": "別忘了帶雨傘。", "options": ["別忘了帶外套。", "別忘了帶雨傘。", "記得帶雨傘。"]},
    {"en": "They are playing basketball outside.", "correct": "他們正在外面打籃球。", "options": ["他們正在外面踢足球。", "他們正在外面打籃球。", "他們正在外面跑步。"]},
    {"en": "What is your favorite food?", "correct": "你最喜歡的食物是什麼？", "options": ["你最喜歡的運動是什麼？", "你最喜歡的食物是什麼？", "你吃飽了嗎？"]},
    {"en": "I have two sisters.", "correct": "我有兩個姊妹。", "options": ["我有兩個兄弟。", "我有兩個姊妹。", "我有兩個孩子。"]},
    {"en": "She wants to be a writer.", "correct": "她想成為一名作家。", "options": ["她想成為一名記者。", "她想成為一名作家。", "她想成為一名編輯。"]},
    {"en": "Close the window, please.", "correct": "請把窗戶關上。", "options": ["請把門關上。", "請把窗戶打開。", "請把窗戶關上。"]},
    {"en": "It's time to go to bed.", "correct": "該睡覺了。", "options": ["該起床了。", "該吃飯了。", "該睡覺了。"]},
    {"en": "He speaks English fluently.", "correct": "他說英文很流利。", "options": ["他說英文很慢。", "他說英文很流利。", "他說英文很爛。"]},
    {"en": "We are planning a trip.", "correct": "我們正在計畫一趟旅行。", "options": ["我們正在計畫一場派對。", "我們正在計畫一趟旅行。", "我們正在規劃工作。"]},
    {"en": "Is this seat taken?", "correct": "這個位置有人坐嗎？", "options": ["這個位置是你的嗎？", "這個位置有人坐嗎？", "這個位置空著嗎？"]},
    {"en": "I am feeling tired today.", "correct": "我今天覺得很累。", "options": ["我今天覺得很餓。", "我今天覺得很累。", "我今天覺得很開心。"]},
    {"en": "She is always on time.", "correct": "她總是準時。", "options": ["她總是遲到。", "她總是準時。", "她有時準時。"]},
    {"en": "Where is the nearest station?", "correct": "最近的車站在哪裡？", "options": ["最近的餐廳在哪裡？", "最近的車站在哪裡？", "火車站在哪裡？"]},
    {"en": "Let's grab lunch together.", "correct": "我們一起去吃午餐吧。", "options": ["我們一起去買午餐吧。", "我們一起去吃午餐吧。", "我們一起去吃晚餐吧。"]},
    {"en": "The store is closed on Sundays.", "correct": "這家店星期日不營業。", "options": ["這家店星期六不營業。", "這家店星期日營業。", "這家店星期日不營業。"]},
    {"en": "He failed the test.", "correct": "他考試不及格。", "options": ["他通過了考試。", "他考試不及格。", "他沒去考試。"]},
    {"en": "I prefer tea to coffee.", "correct": "比起咖啡，我更喜歡茶。", "options": ["比起茶，我更喜歡咖啡。", "比起咖啡，我更喜歡茶。", "我喜歡咖啡和茶。"]},
    {"en": "She is reading a magazine.", "correct": "她正在讀雜誌。", "options": ["她正在讀報紙。", "她正在讀雜誌。", "她正在寫雜誌。"]},
    {"en": "Can you repeat that?", "correct": "你能重複一遍嗎？", "options": ["你能說慢一點嗎？", "你能重複一遍嗎？", "你能解釋一下嗎？"]},
    {"en": "The meeting starts in ten minutes.", "correct": "會議十分鐘後開始。", "options": ["會議半小時後開始。", "會議十分鐘後開始。", "會議已經開始了。"]},
    {"en": "I will call you later.", "correct": "我等一下會打給你。", "options": ["我會再打給你。", "我等一下會打給你。", "我剛打給你。"]}
]
# --- 3. 初始化 Session State ---
if 'quiz_data' not in st.session_state:
    # 確保抽取數量不會超過題庫總數 (min 函數防呆)
    num_questions = min(10, len(question_bank))
    st.session_state.quiz_data = random.sample(question_bank, num_questions)
    st.session_state.current_idx = 0
    st.session_state.score = 0
    st.session_state.show_result = False
    st.session_state.ai_explanation = ""

# --- 4. 介面邏輯 ---
st.title("英語學習測驗")

# 檢查是否測驗中
if st.session_state.current_idx < len(st.session_state.quiz_data):
    q = st.session_state.quiz_data[st.session_state.current_idx]

    st.write(f"### 第 {st.session_state.current_idx + 1} 題")
    st.write(f"**題目:** {q['en']}")

    # 使用 key 確保 Radio 按鈕在切換題目時會重置
    answer = st.radio("請選擇答案：", q['options'], key=f"q_{st.session_state.current_idx}")

    if st.button("提交答案"):
        if answer == q['correct']:
            st.success("✅ 答對了！")
            st.session_state.score += 1
            st.session_state.ai_explanation = None
        else:
            st.error(f"❌ 答錯了。正確答案：{q['correct']}")
            with st.spinner("AI 老師正在解析中..."):
                try:
                    prompt = f"題目: '{q['en']}', 正確: '{q['correct']}', 學生選了: '{answer}'。請簡短解釋錯誤原因。"
                    response = client.models.generate_content(model="gemini-2.0-flash", contents=prompt)
                    st.session_state.ai_explanation = response.text
                except Exception:
                    st.session_state.ai_explanation = "暫時無法連線至 AI 老師。"
        st.session_state.show_result = True

    if st.session_state.show_result:
        if st.session_state.ai_explanation:
            st.info(f"老師解析: {st.session_state.ai_explanation}")
        if st.button("下一題"):
            st.session_state.current_idx += 1
            st.session_state.show_result = False
            st.rerun()

else:
    # 結束畫面
    st.balloons()
    st.write(f"## 測驗結束！你的得分: {st.session_state.score}/{len(st.session_state.quiz_data)}")
    if st.button("重新開始"):
        st.session_state.clear()
        st.rerun()