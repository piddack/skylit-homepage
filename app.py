import streamlit as st

# 페이지 기본 설정
st.set_page_config(
    page_title="유한회사 스카이릿 | Skylit",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# 기업 홈페이지용 커스텀 CSS
st.markdown(
    """
    <style>
    @import url('https://cdn.jsdelivr.net/gh/orioncactus/pretendard/dist/web/static/pretendard.css');

    html, body, [class*="css"] {
        font-family: 'Pretendard', -apple-system, BlinkMacSystemFont, system-ui, Roboto, sans-serif;
        color: #1E293B;
    }

    /* 상단 기본 툴바 및 하단 푸터 숨김 */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    .block-container {
        padding-top: 2rem;
        padding-bottom: 4rem;
        max-width: 1080px;
    }

    /* 브랜드 로고 */
    .brand-title {
        font-size: 1.4rem;
        font-weight: 700;
        letter-spacing: -0.02em;
        color: #0F172A;
    }
    .brand-sub {
        font-size: 0.85rem;
        color: #64748B;
        margin-left: 0.45rem;
        font-weight: 500;
    }

    /* 셀렉트박스 여백 및 폭 보정 */
    div[data-testid="stSelectbox"] {
        min-width: 108px;
    }
    div[data-testid="stSelectbox"] > div > div {
        min-height: 2.5rem;
        border-radius: 8px;
        border-color: #CBD5E1;
        background-color: #FFFFFF;
    }

    /* 히어로 배너 */
    .hero-box {
        background: linear-gradient(135deg, #0F172A 0%, #1E293B 100%);
        color: #F8FAFC;
        padding: 3.75rem 3.25rem;
        border-radius: 16px;
        margin-bottom: 3.25rem;
        box-shadow: 0 10px 25px -5px rgba(15, 23, 42, 0.15);
    }
    .hero-eyebrow {
        font-size: 0.82rem;
        font-weight: 600;
        letter-spacing: 0.1em;
        text-transform: uppercase;
        color: #93C5FD;
        margin-bottom: 0.9rem;
    }
    .hero-title {
        font-size: 2.35rem;
        font-weight: 700;
        line-height: 1.3;
        letter-spacing: -0.02em;
        margin-bottom: 1.15rem;
        color: #FFFFFF;
        word-break: keep-all;
    }
    .hero-desc {
        font-size: 1.05rem;
        line-height: 1.7;
        color: #CBD5E1;
        max-width: 720px;
        word-break: keep-all;
    }

    /* 섹션 타이틀 */
    .section-label {
        font-size: 0.8rem;
        font-weight: 700;
        letter-spacing: 0.1em;
        text-transform: uppercase;
        color: #2563EB;
        margin-bottom: 0.4rem;
    }
    .section-title {
        font-size: 1.65rem;
        font-weight: 700;
        color: #0F172A;
        letter-spacing: -0.02em;
        margin-bottom: 1.75rem;
        word-break: keep-all;
    }

    /* 카드 스타일 */
    .card {
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 12px;
        padding: 1.75rem;
        height: 100%;
        transition: all 0.2s ease;
    }
    .card:hover {
        border-color: #94A3B8;
        box-shadow: 0 4px 12px rgba(15, 23, 42, 0.06);
    }
    .card-num {
        font-size: 0.85rem;
        font-weight: 700;
        color: #2563EB;
        margin-bottom: 0.75rem;
    }
    .card-title {
        font-size: 1.15rem;
        font-weight: 700;
        color: #0F172A;
        margin-bottom: 0.65rem;
        word-break: keep-all;
    }
    .card-text {
        font-size: 0.95rem;
        line-height: 1.65;
        color: #475569;
        word-break: keep-all;
    }

    /* 기업 개요 테이블 */
    .info-table {
        width: 100%;
        border-collapse: collapse;
        margin-top: 0.5rem;
        background: #FFFFFF;
        border-top: 2px solid #0F172A;
    }
    .info-table th, .info-table td {
        padding: 1rem 1.25rem;
        border-bottom: 1px solid #E2E8F0;
        text-align: left;
        font-size: 0.96rem;
        word-break: keep-all;
    }
    .info-table th {
        width: 24%;
        background-color: #F8FAFC;
        color: #334155;
        font-weight: 600;
    }
    .info-table td {
        color: #0F172A;
    }

    /* 푸터 */
    .site-footer {
        margin-top: 4rem;
        padding-top: 2rem;
        border-top: 1px solid #E2E8F0;
        color: #64748B;
        font-size: 0.88rem;
        display: flex;
        justify-content: space-between;
        flex-wrap: wrap;
        gap: 1rem;
    }

    /* 모바일 대응 (화면 폭 640px 이하) */
    @media (max-width: 640px) {
        .block-container {
            padding-top: 1.25rem;
            padding-left: 1rem;
            padding-right: 1rem;
        }
        .brand-title {
            font-size: 1.2rem;
        }
        .brand-sub {
            display: block;
            margin-left: 0;
            margin-top: 0.1rem;
            font-size: 0.78rem;
        }
        .hero-box {
            padding: 2.25rem 1.4rem;
            border-radius: 12px;
            margin-bottom: 2.5rem;
        }
        .hero-title {
            font-size: 1.7rem;
            line-height: 1.32;
        }
        .hero-desc {
            font-size: 0.96rem;
            line-height: 1.65;
        }
        .section-title {
            font-size: 1.4rem;
        }
        .info-table th, .info-table td {
            padding: 0.8rem 0.85rem;
            font-size: 0.9rem;
        }
        .info-table th {
            width: 30%;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# 상단 언어 선택 및 네비게이션 (모바일에서도 드롭다운 폭이 충분히 확보되도록 비율 조정)
col_brand, col_lang = st.columns([2.2, 1], vertical_alignment="center")
with col_brand:
    st.markdown(
        '<div><span class="brand-title">SKYLIT</span>'
        '<span class="brand-sub">유한회사 스카이릿</span></div>',
        unsafe_allow_html=True,
    )
with col_lang:
    lang = st.selectbox(
        "Language",
        ["한국어", "English"],
        label_visibility="collapsed",
    )

st.markdown('<div style="border-bottom: 1px solid #E2E8F0; margin: 0.65rem 0 2.25rem 0;"></div>', unsafe_allow_html=True)

# 1. 히어로 섹션
if lang == "한국어":
    st.markdown(
        """
        <div class="hero-box">
            <div class="hero-eyebrow">Corporate Asset Management & Strategic Investment</div>
            <div class="hero-title">데이터와 원칙 기반의<br>지속 가능한 자산 운용</div>
            <div class="hero-desc">
                유한회사 스카이릿(Skylit)은 체계적인 리스크 관리와 정량적 분석을 바탕으로
                장기적 가치 창출과 안정적인 현금 흐름을 추구하는 자산운용 및 투자 전문 법인입니다.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
else:
    st.markdown(
        """
        <div class="hero-box">
            <div class="hero-eyebrow">Corporate Asset Management & Strategic Investment</div>
            <div class="hero-title">Disciplined Asset Management<br>Driven by Data and Principles</div>
            <div class="hero-desc">
                Skylit is a private investment and asset management firm dedicated to long-term capital
                appreciation and sustainable cash flow through systematic risk control and quantitative research.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

# 2. 핵심 사업 영역 (Core Business)
if lang == "한국어":
    st.markdown('<div class="section-label">Core Business</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-title">주요 사업 영역</div>', unsafe_allow_html=True)
    cards = [
        (
            "01",
            "법인 자산 운용",
            "국내외 상장지수펀드(ETF) 및 우량 자산을 중심으로 현금 흐름과 자본 성장의 균형을 맞춘 포트폴리오를 운용합니다.",
        ),
        (
            "02",
            "정량적 리서치 및 시스템 구축",
            "시장 데이터 분석과 자동화된 모니터링 시스템을 통해 객관적 의사결정 체계를 고도화합니다.",
        ),
        (
            "03",
            "전략적 투자 및 자문",
            "IT·클라우드 산업에 대한 깊은 이해를 바탕으로 유망 기술 기업 및 자산 배분 전략에 대한 인사이트를 제공합니다.",
        ),
    ]
else:
    st.markdown('<div class="section-label">Core Business</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-title">What We Do</div>', unsafe_allow_html=True)
    cards = [
        (
            "01",
            "Corporate Asset Management",
            "Managing balanced portfolios across domestic and global equities and ETFs to achieve steady cash flow and capital growth.",
        ),
        (
            "02",
            "Quantitative Research & Systems",
            "Developing data-driven analytics and automated monitoring pipelines for disciplined investment decisions.",
        ),
        (
            "03",
            "Strategic Investment & Advisory",
            "Leveraging deep enterprise IT and cloud industry expertise to evaluate growth opportunities and asset allocation.",
        ),
    ]

c1, c2, c3 = st.columns(3, gap="medium")
for col, (num, title, desc) in zip([c1, c2, c3], cards):
    with col:
        st.markdown(
            f"""
            <div class="card">
                <div class="card-num">{num}</div>
                <div class="card-title">{title}</div>
                <div class="card-text">{desc}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.markdown('<div style="margin-top: 3.25rem;"></div>', unsafe_allow_html=True)

# 3. 기업 개요 (Corporate Overview)
if lang == "한국어":
    st.markdown('<div class="section-label">Overview</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-title">기업 개요</div>', unsafe_allow_html=True)
    st.markdown(
        """
        <table class="info-table">
            <tr>
                <th>법인명</th>
                <td>유한회사 스카이릿 (Skylit)</td>
            </tr>
            <tr>
                <th>대표이사</th>
                <td>곽동우 (Eric Kwak)</td>
            </tr>
            <tr>
                <th>설립연도</th>
                <td>2026년</td>
            </tr>
            <tr>
                <th>주요 사업</th>
                <td>법인 자산운용, 국내외 유가증권 투자, 데이터 기반 시장 분석</td>
            </tr>
            <tr>
                <th>소재지</th>
                <td>서울특별시 강남구</td>
            </tr>
            <tr>
                <th>문의 이메일</th>
                <td>contact@skylit.co.kr <em>(실제 사용하시는 이메일로 수정)</em></td>
            </tr>
        </table>
        """,
        unsafe_allow_html=True,
    )
else:
    st.markdown('<div class="section-label">Overview</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Corporate Profile</div>', unsafe_allow_html=True)
    st.markdown(
        """
        <table class="info-table">
            <tr>
                <th>Company Name</th>
                <td>Skylit (유한회사 스카이릿)</td>
            </tr>
            <tr>
                <th>CEO / Managing Director</th>
                <td>Eric Kwak (Dongwoo Kwak)</td>
            </tr>
            <tr>
                <th>Established</th>
                <td>2026</td>
            </tr>
            <tr>
                <th>Core Focus</th>
                <td>Corporate Asset Management, Global Equity & ETF Investment, Quantitative Analytics</td>
            </tr>
            <tr>
                <th>Location</th>
                <td>Gangnam-gu, Seoul, Republic of Korea</td>
            </tr>
            <tr>
                <th>Contact</th>
                <td>contact@skylit.co.kr <em>(Update with your official email)</em></td>
            </tr>
        </table>
        """,
        unsafe_allow_html=True,
    )

# 4. 푸터
st.markdown(
    """
    <div class="site-footer">
        <div><strong>유한회사 스카이릿 (Skylit)</strong> · 대표이사 곽동우</div>
        <div>© 2026 Skylit. All rights reserved.</div>
    </div>
    """,
    unsafe_allow_html=True,
)
