import cv2

# 타겟 서버 주소 (인증 없음)
url = "rtsp://localhost:8554/live"

# 영상 스트림 열기
cap = cv2.VideoCapture(url)

print("영상을 불러오는 중입니다... (창을 닫으려면 'q'를 누르세요)")

while True:
    ret, frame = cap.read() 
    
    if not ret:
        print("영상을 가져올 수 없습니다. 서버와 송출 상태를 확인하세요.")
        break

    # 해커 화면에 영상 출력
    cv2.imshow("HACKED VIEW", frame) 

    # 'q' 키를 누르면 종료
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()