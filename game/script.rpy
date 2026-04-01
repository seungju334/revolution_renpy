# 이 파일에 게임 스크립트를 입력합니다.

# image 문을 사용해 이미지를 정의합니다.
# image eileen happy = "eileen_happy.png"
image cow = "cow.png"
image main = "main.png"
image girl1 = "girl1.png"
image girl2 = "girl2.png"

# 게임에서 사용할 캐릭터를 정의합니다.
define name = Character('양승주', color="#122fee")
define girl1 = Character('경잠녀', color= "#ff1db0")
define girl2 = Character('고토 히토리', color= "#ff1d1d")


# 여기에서부터 게임이 시작합니다.
label start:

    name "아 여기가 어디지"

    show main at center 
    name "나의 꿈을 펼칠 곳인가"

    name "어떤 여자를 선택하지?"
    hide main

    show girl1 at left
    show girl2 at right 

    menu:
        "경잠녀":
            jump girl1
            
        "고토 히토리":
            jump girl2   
            




label girl1:
    hide girl2
    show girl1 at center
    girl1 "현명한 선택은 경평"

    return

label girl2:
    hide girl1
    show girl2 at center
    girl2 "우으으.."

    return

label bad_ending:
    show cow

    "신" "눈을 떴구나 다시 감아라."

    return

