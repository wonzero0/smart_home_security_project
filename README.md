# 🏠 스마트홈 영상 탈취 모의해킹 및 보안 전송 시스템

> **Docker 기반 가상 스마트홈 환경에서 월패드·홈캠 해킹 시나리오를 재현하고, RTSP over TLS(RTSPS)를 적용하여 영상 데이터를 안전하게 보호하는 보안 시스템 구축 프로젝트**

---

## 📌 프로젝트 개요

| 항목 | 내용 |
|------|------|
| **프로젝트명** | 스마트홈 영상 탈취 모의해킹 및 보안 전송 시스템 |
| **주제** | 가상 환경 기반 스마트홈(월패드, 홈캠) 영상 탈취 모의해킹 및 보안 전송 시스템 구축 |
| **개발 인원** | 1명 (개인 프로젝트) |
| **진행 기간** | 2026.01.03 ~ 2026.03.01 (8주) |
| **개발 환경** | Docker 기반 가상 환경 |

### 🎯 기획 의도

실제 하드웨어 없이 Docker 컨테이너를 활용하여 스마트홈 네트워크를 가상으로 구성하고, RTSP 프로토콜의 평문 전송 취약점을 분석하였다. 이후 **RTSP over TLS(RTSPS)** 및 접근 제어 기술을 적용하여 영상 데이터의 안전한 전송 환경을 구축하는 것을 목표로 한다.

---

# 📖 Background

## 사회적 이슈

최근 아파트 **월패드** 및 **홈캠**이 해킹되어 개인의 사생활 영상이 다크웹에서 불법 유통되는 사례가 지속적으로 발생하고 있다.

## 기술적 문제점

- RTSP 스트림이 평문으로 전송되어 패킷 스니핑에 취약
- 초기 비밀번호 및 취약한 인증 체계 사용
- 접근 제어 부족으로 비인가 사용자의 영상 열람 가능

## 프로젝트 필요성

물리적인 장비 교체 없이도 네트워크 계층에서 영상 데이터를 안전하게 보호할 수 있는

- RTSPS(TLS 기반 암호화)
- 인증 기반 접근 제어
- 침입 탐지(IDS)

기술을 구현하여 스마트홈 보안을 강화한다.

---

# ⚠️ Threat Modeling

## 1. RTSP Stream Hijacking

- 인증 없이 열린 RTSP 포트(554/8554) 접근
- 영상 스트림 무단 열람

## 2. Packet Sniffing

- Wireshark 등을 이용한 패킷 가로채기
- 평문 RTSP 데이터 복원

## 3. Unauthorized Access

- 포트 스캐닝
- 무차별 대입 공격(Brute Force)
- 자동화 스크립트를 통한 비인가 접근

---

# 🎯 Project Goals

## ✅ 가상 스마트홈 환경 구축

- Docker 기반 스마트홈 네트워크 구성
- FFmpeg를 이용한 가상 CCTV 구축
- MediaMTX 기반 RTSP 서버 운영

## ✅ Red Team (공격)

- 취약한 RTSP 서버 탐지
- 자동 포트 스캔
- 영상 탈취 자동화
- 스크린샷 저장

## ✅ Blue Team (방어)

- RTSP over TLS(RTSPS) 적용
- TLS 인증서 구축
- 접근 제어(ID/PW)
- IDS 기반 침입 탐지

---

# 🛠 Tech Stack

| 분야 | 기술 |
|------|------|
| **Virtualization** | Docker, Docker Compose |
| **Media Server** | MediaMTX (rtsp-simple-server) |
| **Streaming** | RTSP, RTP, FFmpeg, H.264 |
| **Programming** | Python |
| **Libraries** | OpenCV, Socket, Scapy |
| **Security** | OpenSSL, Wireshark, Nmap |

---

# 📅 Roadmap

## Week 1. 가상 스마트홈 환경 구축

### RTSP 서버 구축

- MediaMTX Docker 배포
- 8554 포트 서비스 구성

### 가상 CCTV 구축

- FFmpeg를 이용한 영상 송출
- RTSP TCP 모드 사용
- H.264 인코딩

### 공격 시뮬레이션

- Python + OpenCV
- RTSP Viewer 제작
- 인증 없는 영상 탈취

---

## Week 2. 취약점 탐색 자동화

### 포트 스캐너 개발

- Python Socket
- 1~254 IP 대역 탐색
- RTSP 서버 자동 탐지

### 자동 영상 캡처

- 탐지 즉시 RTSP 접속
- 실시간 프레임 저장
- JPG 스크린샷 생성

---

## Week 3. 스마트홈 보안 강화

### TLS 적용

- OpenSSL 사설 인증서 생성
- RTSPS(8322) 적용

### 접근 제어

- ID/PW 인증
- ACL 설정

### 공격 고도화

- TLS Verify 우회
- `tls_verify=0`
- 암호화 스트림 접근 검증

---

## Week 4. IDS 구축

### 실시간 로그 수집

- Docker 로그 파이프라인 구축
- Python subprocess 활용

### 침입 탐지

탐지 대상

- Unauthorized Access
- Authentication Failure
- EOF Error
- Port Scan

탐지 시

- 즉시 경고 출력
- IDS 로그 저장

---

## Week 5. 통합 테스트 및 성능 검증

### Wireshark 분석

#### RTSP (8554)

- DESCRIBE 요청 확인
- URI 평문 노출
- 인증 정보 확인 가능

#### RTSPS (8322)

- TLS Handshake 수행
- Payload 암호화 확인
- MITM 공격 방어 검증

### 리소스 사용량

| 항목 | 결과 |
|------|------:|
| CPU | 약 **1.52%** |
| Memory | 약 **9.79 MB** |

IoT Edge Device에서도 충분히 운영 가능한 경량 시스템임을 확인하였다.

---

# 🔐 Security Architecture

```text
          공격자
             │
      Port Scan / Sniffing
             │
             ▼
    ┌──────────────────┐
    │   Docker Network │
    └──────────────────┘
             │
      ┌─────────────┐
      │ MediaMTX    │
      │ RTSP Server │
      └─────────────┘
        │         │
        │         │
   RTSP │     RTSPS(TLS)
        │         │
        ▼         ▼
  평문 전송     암호화 전송
        │         │
        └────┬────┘
             ▼
      IDS Monitoring
             │
     Unauthorized 탐지
             │
         Alert 발생
```

---

# 📈 Project Flow

```text
가상 CCTV 생성
        │
        ▼
MediaMTX RTSP 서버 구축
        │
        ▼
RTSP 취약점 분석
        │
        ▼
포트 스캔 및 영상 탈취
        │
        ▼
TLS 적용 (RTSPS)
        │
        ▼
접근 제어(ID/PW)
        │
        ▼
IDS 구축
        │
        ▼
패킷 분석 및 성능 검증
```

---

# ✅ Expected Outcomes

- Docker 기반 스마트홈 보안 테스트 환경 구축
- RTSP 프로토콜의 보안 취약점 분석 및 재현
- RTSP over TLS(RTSPS)를 통한 영상 데이터 암호화 구현
- 인증 기반 접근 제어 및 IDS를 통한 보안 강화
- 공격(Red Team)부터 방어(Blue Team)까지 전 과정을 경험하는 보안 파이프라인 완성
- IoT 및 스마트홈 환경에서 적용 가능한 경량 보안 솔루션 설계 및 검증

---

# 📚 핵심 기술

- Docker Virtualization
- MediaMTX
- RTSP / RTSPS
- FFmpeg
- OpenSSL
- Python
- OpenCV
- Socket Programming
- Scapy
- Wireshark
- Nmap
- IDS Monitoring
- Network Security
- Smart Home Security
- CCTV Security