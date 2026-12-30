"""챕터 02 - if elif else
"""
입력 = input("점수 :")
if 입력.isdigit == True:
    점수 = int(입력)
    if 점수 >= 90: # 만약 점수가 90점 이상이면 등급을 A로 설정
        등급 = "A"    
    elif 점수 >= 80:
        등급 = "B"
    elif 점수 >= 70:
        등급 = "C" 
    else:
        등급 = "F"
    print(f"{점수}점 -> {등급}")  

    if 점수 >= 90:
        print("우수상")
    print("판정 끝")
else:
    print("숫자만 입력 해주세요")        