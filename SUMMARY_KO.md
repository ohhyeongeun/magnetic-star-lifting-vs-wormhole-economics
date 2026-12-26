# 한국어 요약 (Executive Summary)

**제목:** 자기장 고리 기반 항성 물질 채굴(Star Lifting) vs. 횡단 가능 웜홀 추출: 기계식 채굴의 불가능성과 5분 유지비가 100년 수확량을 넘는 조건  
**저자:** 오현근 (`Hyeon-Geun Oh`, `吳賢根`)  
**소속:** 청주대학교 인문사회대학 지적학과 (`Department of Land Management, College of Humanities and Social Sciences, Cheongju University, Cheongju, Republic of Korea`)  
**ORCID:** https://orcid.org/0009-0007-6327-2520

## 핵심 테제

> "어케 퍼오긴 가서 삽으로 떠올순 없잖아. 자석들로 고리를 만들어서 눌러준 다음에 포집기로 가져와야해. 웜홀로 퍼올수도 있기야 하겟지만 그랫다간 거기서 100년동안 퍼올리는 물질보다 5분 유지비가 더 비쌀듯."

본 워킹 페이퍼는 이 직관적인 공학·경제성 가설을 표준 물리 상수(CODATA 2018 / IAU 2015 기준)와 기존 천체물리·일반상대론 문헌(Criswell 1985; Beech 2008; Morris & Thorne 1988; Visser 1995; Ford & Roman 1996; Visser, Kar & Dadhich 2003)을 바탕으로 정량화한다. 모든 주문-크기(order-of-magnitude) 수치는 실측값이 아닌 **모델 계산 및 추정치**로 명확히 구분하여 표기하였다.

## 1. 기계식 "삽질(Scooping)"이 물리적으로 불가능한 이유

- **열·복사 환경:** 태양 광구의 유효온도 $T_{\mathrm{eff}} = 5772\ \mathrm{K}$ 및 복사 플럭스 $F_\odot \approx 6.294 \times 10^7\ \mathrm{W\,m^{-2}}$는 알려진 모든 고체 재료의 녹는점/승화점(텅스텐 $\sim 3695\ \mathrm{K}$, 탄화탄탈럼·하프늄 계열 $\sim 4215\ \mathrm{K}$)을 훨씬 초과한다.
- **중력 및 탈출 비용:** 태양 표면 중력은 $g_\odot \approx 274.2\ \mathrm{m\,s^{-2}}$ ($\approx 28\,g_\oplus$), 탈출속도는 $v_{\mathrm{esc}} \approx 617.7\ \mathrm{km\,s^{-1}}$이며, 단위 질량당 최소 중력 탈출 에너지는 $\varepsilon_{\mathrm{esc}} = G M_\odot / R_\odot \approx 1.908 \times 10^{11}\ \mathrm{J\,kg^{-1}}$이다.
- **플라즈마·MHD 결합:** 항성 대기는 고온 전리 플라즈마(수소/헬륨 중심)이며 자기 레이놀즈 수가 매우 커서 기계적 구조체와 부딪히기보다 자기장선과 결합(Alfvén frozen-in flux)한다. 따라서 고체 바스켓으로 물질을 퍼올리는 방식은 성립할 수 없다.

## 2. 자기장 고리 압착(Huff-n-Puff) 및 포집기 아키텍처

- **자기압:** $P_B = B^2 / (2\mu_0)$
  - $B = 1\ \mathrm{T} \Rightarrow P_B \approx 3.98 \times 10^5\ \mathrm{Pa}$ ($\approx 3.93\ \mathrm{atm}$)
  - $B = 10\ \mathrm{T} \Rightarrow P_B \approx 3.98 \times 10^7\ \mathrm{Pa}$ ($\approx 393\ \mathrm{atm}$)
  - $B = 100\ \mathrm{T} \Rightarrow P_B \approx 3.98 \times 10^9\ \mathrm{Pa}$ ($\approx 3.93 \times 10^4\ \mathrm{atm}$)
  - 광구 기체압($\sim 10^4\ \mathrm{Pa}$), 채층($\sim 1\ \mathrm{Pa}$), 코로나($\sim 10^{-2}\ \mathrm{Pa}$)에 비해 수 테슬라(T) 수준에서도 플라즈마 베타 $\beta = P_{\mathrm{gas}} / P_B \ll 1$을 달성해 자기 노즐·자기 거울 압착으로 플라즈마를 극지방 개방 자기력선을 따라 외부 포집기로 유도할 수 있다.
- **기준 시나리오(Industrial: 태양 광도의 $1\%$ 투입, 효율 $\eta = 10\%$):**
  - 질량 추출률: $\dot{M} \approx 2.01 \times 10^{12}\ \mathrm{kg\,s^{-1}}$
  - **100년 수확 질량:** $M_{100} \approx 6.33 \times 10^{21}\ \mathrm{kg}$ ($\approx 1.06 \times 10^{-3}\,M_\oplus$, $\approx 3.18 \times 10^{-9}\,M_\odot$)
  - 100년 정지질량 에너지 환산 ($E=mc^2$): $E_{\mathrm{rest}} \approx 5.69 \times 10^{38}\ \mathrm{J}$
  - 100년 실사용 핵융합 잠재 에너지 ($H \to He$, $X=0.73$): $E_{\mathrm{fusion}} \approx 2.91 \times 10^{36}\ \mathrm{J}$
  - 투입 에너지 대비 핵융합 에너지 배수: 약 $241\times$

## 3. 횡단 가능 웜홀 5분(300초) 유지비 vs. 100년 수확량

Morris–Thorne 횡단 가능 웜홀은 목(throat) 반지름 $r_0$에서 영에너지조건(NEC)을 위반하는 외래 물질(exotic matter, 음의 에너지 밀도)을 요구한다.

- **특성 척도(최솟값이 아님):** $|E_{\mathrm{MT}}(r_0)| = \frac{c^4}{G} r_0$
  - **$r_0 = 1\ \mathrm{m}$ 웜홀:** $|M_{\mathrm{exotic}}| \approx 1.35 \times 10^{27}\ \mathrm{kg}$ ($\approx 6.77 \times 10^{-4}\,M_\odot$), $|E_{\mathrm{MT}}| \approx 1.21 \times 10^{44}\ \mathrm{J}$
  - 산업 규모 100년 수확량의 정지질량 에너지($5.69 \times 10^{38}\ \mathrm{J}$) 대비 **약 $2.13 \times 10^5$배**, 핵융합 에너지($2.91 \times 10^{36}\ \mathrm{J}$) 대비 **약 $4.16 \times 10^7$배** 더 크다.
  - **$r_0 = 1\ \mathrm{km}$ 웜홀:** $|M_{\mathrm{exotic}}| \approx 0.677\,M_\odot$, $|E_{\mathrm{MT}}| \approx 1.21 \times 10^{47}\ \mathrm{J}$ (100년 산업 정지질량 에너지의 **약 $2.13 \times 10^8$배**, 핵융합 에너지의 **약 $4.16 \times 10^{10}$배**).
- **5분(300초) 전량 재보충 가정:** 외래 물질 전부를 시간 척도 $t_c = r_0 / c$마다 다시 채워야 한다고 가정하면 $r_0$가 약분되어
  $$E_{\mathrm{dyn}}(300\,\mathrm{s}) = \frac{c^5}{G}\times 300\,\mathrm{s} \approx 1.09 \times 10^{55}\ \mathrm{J}$$
  가 되어 산업 규모 100년 정지질량 에너지의 **약 $1.91 \times 10^{16}$배**에 이른다. 정적 해에는 이런 재보충이 필요 없으므로, 이는 유도된 유지비가 아니라 비관적 가정이다.
- **이론적 단서(Visser, Kar & Dadhich 2003):** 수학적으로 외래 물질의 부피 적분을 임의로 작게 만드는 구간별 계량(piecewise metric)이 존재한다. 따라서 $c^4 r_0/G$는 하한이 아니며, $r_0 = 1\ \mathrm{m}$에서 실제 요구량이 이 척도의 $4.7 \times 10^{-6}$배(정지질량 에너지 기준) 또는 $2.4 \times 10^{-8}$배(핵융합 에너지 기준)보다 작으면 비교 결과가 뒤집힌다. 다만 이런 해도 Ford–Roman(1996) 양자 부등식의 강한 제약을 받으며, 거시적 음의 에너지를 생성·포집·유지할 알려진 물리적 메커니즘이 없다.

## 결론

웜홀 유지에 $c^4 r_0/G$ 규모의 외래 에너지가 든다고 **가정하면**, 5분은커녕 목을 한 번 여는 데 필요한 에너지만으로도 산업 규모 100년 수확량의 에너지 가치를 수십만~수백억 배 넘는다. 그러나 이 척도는 하한이 아니므로, 에너지 비교만으로 웜홀 방식을 배제할 수는 없다. **자기장 고리 기반 플라즈마 압착(Huff-n-Puff) 및 포집** 방식을 택할 더 확실한 근거는, 이 방식이 알려진 물리에 기대는 반면 거시적 외래 물질을 만들 방법은 알려져 있지 않다는 점이다.

## AI 활용 고지

본 연구 문서와 분석 스크립트는 저자의 핵심 물리·경제 테제와 설계 요구사항을 바탕으로 AI 보조 도구의 도움을 받아 수식 정리, 문헌 검색 확인, 파이썬 시뮬레이션 및 시각화 코드 작성, 영문/국문 초안 편집을 수행하였다. 최종 과학적 타당성 검토와 책임은 저자에게 있다.
