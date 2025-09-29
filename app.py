import os
import random
from dotenv import load_dotenv
from slack_bolt import App

# .env 파일에서 환경 변수 로드
load_dotenv()

# 슬랙 앱 초기화
app = App(
    token=os.environ.get("SLACK_BOT_TOKEN"),
    signing_secret=os.environ.get("SLACK_SIGNING_SECRET")
)

# 추천할 점심 메뉴 리스트
lunch_menu = {
    "한식":["든든한 국밥", "김치찌개", "부대찌개", "떡볶이", "순두부찌개", "제육볶음"],
    "양식":["파스타", "리조또", "피자", "스테이크", "샐러드"],
    "중식":["짜장면", "짬뽕", "마라탕", "탕수육", "동파육", "볶음밥"],
    "일식":["초밥", "돈까스", "회덮밥", "규동", "마제소바", "우동", "라멘"] 
}

# 옵션이 없을 경우 모든 메뉴를 하나로 합친 리스트 필요
all_menus = []
for menu_list in lunch_menu.values():
    all_menus.extend(menu_list)

@app.command("/점심")
def recommend_lunch(ack, say, command):
    # 슬랙의 요청에 3초 안에 응답
    ack()
    
    # 사용자가 입력한 텍스트(옵션)를 가져옴
    # .strip()은 앞뒤 공백을 제거
    category = command['text'].strip()

    try:
        if not category:
            # 옵션이 없는 경우 (그냥 /점심) 모든 메뉴 리스트에서 랜덤 선택
            today_menu = random.choice(all_menus)
            say(f"오늘 점심으로는 '{today_menu}'(은)는 어떠세요? 🍚")
        
        elif category in lunch_menu:
            # 카테고리가 있는 경우 (예: /점심 한식) 해당 카테고리의 메뉴 리스트에서 랜덤 선택
            menu_list = lunch_menu[category]
            today_menu = random.choice(menu_list)
            say(f"'{today_menu}'(으)로 든든하게 드세요! 😋")
        
        else:
            # 모르는 카테고리인 경우 선택 가능한 카테고리 목록을 알려줌
            available_categories = ", ".join(lunch_menu.keys())
            say(f"'{category}'(은)는 아직 등록되지 않은 카테고리입니다. 😥\n"
                f"선택 가능한 옵션: [{available_categories}]\n"
                f"또는 `/점심`만 입력하시면 전체 메뉴에서 추천해 드립니다!")

    except Exception as e:
        print(f"Error: {e}")
        say("오류가 발생했어요.")

# 앱 실행
if __name__ == "__main__":
    port=int(os.environ.get("PORT", 3000))
    app.start(port=port)        