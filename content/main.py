# 메인 페이지 — 허브 역할. 모든 키워드를 밀어 넣지 않고 상세 페이지로 연결한다.
from .site import BASE_URL, BRAND, PHONE, PHONE_DISPLAY
from .pricing import PRICING

_JSONLD = f"""<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "HealthAndBeautyBusiness",
  "name": "{BRAND}",
  "telephone": "{PHONE}",
  "url": "{BASE_URL}/",
  "image": "{BASE_URL}/assets/og-image.png",
  "description": "종로구 전지역 방문 출장마사지·홈타이 예약 안내",
  "areaServed": {{
    "@type": "AdministrativeArea",
    "name": "서울특별시 종로구"
  }},
  "openingHours": "Mo-Su 00:00-24:00",
  "priceRange": "₩90,000 - ₩180,000"
}}
</script>
<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {{
      "@type": "Question",
      "name": "종로구 전지역 방문이 가능한가요?",
      "acceptedAnswer": {{
        "@type": "Answer",
        "text": "예약 시간, 정확한 위치, 배정 상황에 따라 가능 여부가 달라집니다. 지역별 안내 페이지에서 청운효자동, 사직동, 가회동, 혜화동, 창신동 등 14개 대표 동 기준으로 확인할 수 있습니다."
      }}
    }},
    {{
      "@type": "Question",
      "name": "광화문역이나 종로3가역 근처도 가능한가요?",
      "acceptedAnswer": {{
        "@type": "Answer",
        "text": "주요 역세권은 역 상세 페이지에서 주변 생활권과 함께 안내합니다. 정확한 가능 여부는 예약 시 위치를 기준으로 확인합니다."
      }}
    }},
    {{
      "@type": "Question",
      "name": "창신1·2·3동은 왜 따로 없나요?",
      "acceptedAnswer": {{
        "@type": "Answer",
        "text": "창신1·2·3동은 창신동, 숭인1·2동은 숭인동 대표 페이지에서 통합 안내하여 중복 페이지 위험을 줄입니다."
      }}
    }},
    {{
      "@type": "Question",
      "name": "당일 예약도 가능한가요?",
      "acceptedAnswer": {{
        "@type": "Answer",
        "text": "가능할 수 있지만 평일 저녁과 주말은 문의가 많을 수 있어 사전 예약을 권장합니다."
      }}
    }},
    {{
      "@type": "Question",
      "name": "테마별 관리는 어디에서 확인하나요?",
      "acceptedAnswer": {{
        "@type": "Answer",
        "text": "스웨디시, 타이마사지, 홈케어 등 테마별 안내 페이지에서 특징과 추천 대상을 확인할 수 있습니다."
      }}
    }}
  ]
}}
</script>
"""

_HERO = f"""<section class="hero">
  <div class="hero-inner">
    <p class="hero-badge">Premium Visiting Spa · 종로구 전지역</p>
    <h1>종로 출장마사지·홈타이<br>지역별 예약 안내</h1>
    <p class="hero-lead">샵까지 갈 필요 없이, 계신 곳에서 받는 프리미엄 방문 관리.<br>자택·오피스텔·숙소 어디든 전화 한 통이면 예약이 끝납니다.</p>
    <div class="hero-actions">
      <a class="hero-btn primary" href="tel:{PHONE}">📞 {PHONE_DISPLAY}</a>
      <a class="hero-btn" href="/courses/">코스 안내 보기</a>
    </div>
    <ul class="hero-stats">
      <li><strong>14개</strong><span>대표 지역</span></li>
      <li><strong>12개</strong><span>역세권 안내</span></li>
      <li><strong>14개</strong><span>관리 테마</span></li>
      <li><strong>24시간</strong><span>예약 상담</span></li>
    </ul>
  </div>
</section>
"""

_BODY = f"""
<section id="service">
<h2>종로구에서 출장마사지를 찾는 이유</h2>
<p>종로 출장마사지와 종로 홈타이를 찾는 분들은 대부분 이동 시간을 줄이고, 지금 계신 위치에서 편하게 관리받을 수 있는지를 먼저 확인합니다. 종로구는 광화문·종각·종로3가·대학로·경복궁·안국처럼 업무와 관광, 문화 동선이 겹치는 지역이 많고, 평창동·부암동·무악동처럼 조용한 주거권도 함께 있는 곳입니다. 그래서 이 페이지는 예약 문구만 보여주는 방식이 아니라, 종로구 안에서 어떤 지역과 역세권을 기준으로 방문 가능 여부를 확인해야 하는지 정리하는 안내형 허브로 구성했습니다. 자세한 내용은 지역별·지하철역별·테마별 안내 페이지에서 이어집니다. {BRAND}는 예약 확인부터 방문 관리까지 정해진 절차에 따라 진행합니다.</p>
</section>

<section id="hometai">
<h2>종로 홈타이 이용 전 확인할 사항</h2>
<p>종로 홈타이는 숙소, 자택, 사무실 인근에서 예약 전 가능 여부를 확인한 뒤 이용하는 방문형 관리 서비스입니다. 키워드를 억지로 반복하기보다, 이용 전에 무엇을 확인해야 하는지를 먼저 짚는 것이 안전합니다. 예약 전에는 관리 가능 시간, 방문 가능 주소, 추가 이동 안내, 결제 방식, 변경·취소 기준을 확인해 주세요. 종로는 업무지구와 관광지, 주거지가 함께 있어 시간대에 따라 이동 난이도가 달라집니다. 광화문과 종각 일대는 평일 저녁 수요가 많고, 혜화와 이화동은 공연·대학로 일정 이후 문의가 생기며, 평창동과 부암동은 차량 이동 기준 안내가 더 중요합니다.</p>
</section>

<section id="areas">
<h2>행정동별 방문 가능 지역 안내</h2>
<p>종로구청 동주민센터 기준으로 종로구는 아래 행정동으로 구성됩니다. 각 페이지에서는 해당 생활권의 특징, 가까운 역세권, 방문 전 확인사항, 예약 가능 시간을 동마다 고유한 내용으로 설명합니다. 창신1·2·3동은 창신동, 숭인1·2동은 숭인동으로 통합해 중복을 방지했습니다. 거주하시거나 머무시는 동을 선택해 주세요.</p>
<ul class="card-grid">
<li><a href="/jongno/chungunhyoja-chuljangmassage/">청운효자동</a></li>
<li><a href="/jongno/sajik-chuljangmassage/">사직동</a></li>
<li><a href="/jongno/samcheong-chuljangmassage/">삼청동</a></li>
<li><a href="/jongno/buam-chuljangmassage/">부암동</a></li>
<li><a href="/jongno/pyeongchang-chuljangmassage/">평창동</a></li>
<li><a href="/jongno/muak-chuljangmassage/">무악동</a></li>
<li><a href="/jongno/gyonam-chuljangmassage/">교남동</a></li>
<li><a href="/jongno/gahoe-chuljangmassage/">가회동</a></li>
<li><a href="/jongno/jongno-1-4ga-chuljangmassage/">종로1·2·3·4가동</a></li>
<li><a href="/jongno/jongno-5-6ga-chuljangmassage/">종로5·6가동</a></li>
<li><a href="/jongno/ihwa-chuljangmassage/">이화동</a></li>
<li><a href="/jongno/hyehwa-chuljangmassage/">혜화동</a></li>
<li><a href="/jongno/changsin-chuljangmassage/">창신동</a></li>
<li><a href="/jongno/sungin-chuljangmassage/">숭인동</a></li>
</ul>
<p>종로구 전체 구조가 궁금하시면 <a href="/jongno/">종로구 전체 안내</a>에서 한눈에 확인하실 수 있습니다.</p>
</section>

<section id="stations">
<h2>지하철역별 출장마사지 지역 SEO 안내</h2>
<p>역 기준 안내는 종로구를 지나는 1·3·4·5·6호선 주요 역세권을 기준으로 구성합니다. 종각역 출장마사지, 종로3가역 출장마사지, 광화문역 출장마사지, 혜화역 출장마사지처럼 실제 검색어에 가까운 제목을 쓰되, 역 이름만 바꾸고 같은 본문을 반복하지 않습니다. 각 역 페이지에는 주변 동선, 이용 시간대, 근처 행정동, 예약 전 확인사항을 다르게 담았습니다. 서대문역과 독립문역은 종로 생활권 검색 수요가 있어 경계권 역세권으로 함께 운영합니다.</p>
<ul class="card-grid">
<li><a href="/jongno/gwanghwamun-station-chuljangmassage/">광화문역</a></li>
<li><a href="/jongno/jonggak-station-chuljangmassage/">종각역</a></li>
<li><a href="/jongno/jongno3ga-station-chuljangmassage/">종로3가역</a></li>
<li><a href="/jongno/jongno5ga-station-chuljangmassage/">종로5가역</a></li>
<li><a href="/jongno/dongdaemun-station-chuljangmassage/">동대문역</a></li>
<li><a href="/jongno/gyeongbokgung-station-chuljangmassage/">경복궁역</a></li>
<li><a href="/jongno/anguk-station-chuljangmassage/">안국역</a></li>
<li><a href="/jongno/hyehwa-station-chuljangmassage/">혜화역</a></li>
<li><a href="/jongno/dongmyo-station-chuljangmassage/">동묘앞역</a></li>
<li><a href="/jongno/changsin-station-chuljangmassage/">창신역</a></li>
<li><a href="/jongno/seodaemun-station-chuljangmassage/">서대문역</a></li>
<li><a href="/jongno/dongnimmun-station-chuljangmassage/">독립문역</a></li>
</ul>
</section>

<section id="themes">
<h2>테마별 관리 안내</h2>
<p>테마별 안내에서는 관리 유형별 특징, 추천 대상, 예약 전 확인사항을 설명합니다. 테마는 각각 독립 페이지로 운영하며, 지역 페이지와 역 페이지에서는 관련 테마로 연결만 합니다. 종로3가역 스웨디시처럼 지역·역·테마를 조합한 페이지는 만들지 않으니, 원하시는 관리 유형을 먼저 고른 뒤 예약 시 위치를 알려주시면 됩니다.</p>
<ul class="card-grid">
<li><a href="/themes/swedish/">스웨디시</a></li>
<li><a href="/themes/lomilomi/">로미로미</a></li>
<li><a href="/themes/thai/">타이마사지</a></li>
<li><a href="/themes/chinese/">중국마사지</a></li>
<li><a href="/themes/aroma/">아로마테라피</a></li>
<li><a href="/themes/homecare/">홈케어</a></li>
<li><a href="/themes/hotel-style/">호텔식마사지</a></li>
<li><a href="/themes/foot/">발마사지</a></li>
<li><a href="/themes/sports/">스포츠·경락</a></li>
<li><a href="/themes/skincare/">스킨케어</a></li>
<li><a href="/themes/waxing/">왁싱</a></li>
<li><a href="/themes/couple/">커플 관리</a></li>
<li><a href="/themes/24hours/">24시간</a></li>
<li><a href="/themes/overnight/">수면 가능</a></li>
</ul>
</section>

<section id="course">
<h2>코스 선택 안내</h2>
<p>코스는 이용 목적과 그날의 컨디션에 따라 고르시는 것이 좋습니다. 누적된 피로를 풀고 싶은 분, 편안한 휴식이 필요한 분, 운동 후 근육 이완이 필요한 분, 숙소로 방문을 원하시는 분, 커플이 함께 받고 싶은 분 등 상황에 맞는 선택 기준을 <a href="/courses/">코스안내</a> 페이지에서 자세히 다룹니다. 고민되시면 예약 전화에서 상태를 말씀해 주세요. 함께 정해 드립니다.</p>
</section>

<section id="check">
<h2>예약 전 체크해야 할 기준</h2>
<p>원활한 방문 관리를 위해 정확한 주소, 공동현관 출입 방법, 주차 가능 여부, 조용한 공간 확보 여부를 미리 확인해 주시면 좋습니다. 종로는 도심 한옥과 골목, 고지대 주택가, 호텔과 오피스텔이 모두 섞여 있어 건물 유형을 함께 알려주시면 방문 준비가 수월합니다. 자세한 절차는 <a href="/reservation/">예약안내</a>에서 확인하실 수 있습니다.</p>
</section>

<section id="safety">
<h2>위생 및 안전 안내</h2>
<p>건전하고 안전한 방문 관리를 위해 위생 기준, 예약 정보 확인, 개인정보 보호, 금지행위 안내를 명확히 제공합니다. 불법 서비스, 선정적 표현, 허위 후기, 과도한 할인 문구는 사용하지 않으며, 정상적인 방문 관리 안내와 지역별 가능 범위, 예약 절차, 이용 전 주의사항을 분명하게 보여드립니다. 불법적이거나 무리한 요청은 어떤 경우에도 진행하지 않습니다.</p>
</section>

<section id="faq">
<h2>자주 묻는 질문</h2>
<div class="faq-item">
<h3>종로구 전지역 방문이 가능한가요?</h3>
<p>예약 시간, 정확한 위치, 배정 상황에 따라 가능 여부가 달라집니다. 지역별 안내 페이지에서 청운효자동, 사직동, 가회동, 혜화동, 창신동 등 14개 대표 동 기준으로 확인할 수 있습니다.</p>
</div>
<div class="faq-item">
<h3>광화문역이나 종로3가역 근처도 가능한가요?</h3>
<p>주요 역세권은 역 상세 페이지에서 주변 생활권과 함께 안내합니다. 정확한 가능 여부는 예약 시 위치를 기준으로 확인합니다.</p>
</div>
<div class="faq-item">
<h3>창신1·2·3동은 왜 따로 없나요?</h3>
<p>창신1·2·3동은 창신동, 숭인1·2동은 숭인동 대표 페이지에서 통합 안내하여 중복 페이지 위험을 줄입니다.</p>
</div>
<div class="faq-item">
<h3>당일 예약도 가능한가요?</h3>
<p>가능할 수 있지만 평일 저녁과 주말은 문의가 많을 수 있어 사전 예약을 권장합니다.</p>
</div>
<div class="faq-item">
<h3>테마별 관리는 어디에서 확인하나요?</h3>
<p>스웨디시, 타이마사지, 홈케어 등 테마별 안내 페이지에서 특징과 추천 대상을 확인할 수 있습니다.</p>
</div>
</section>

{PRICING}
<section id="contact" class="cta">
<h2>예약문의</h2>
<p>종로구 방문 관리 예약과 상담은 전화로 가장 빠르게 진행됩니다. 위치와 희망 시간을 알려주시면 가능 여부를 바로 확인해 드립니다.</p>
<a class="cta-phone" href="tel:{PHONE}">{PHONE_DISPLAY}</a>
</section>
"""

PAGE = {
    "path": "",
    "title": "종로 출장마사지｜종로구 홈타이 지역별 예약 안내",
    "desc": "종로 출장마사지·홈타이 예약 전 확인할 지역, 역세권, 이용 가이드를 정리했습니다.",
    "h1": "종로 출장마사지·홈타이 지역별 예약 안내",
    "body": _BODY,
    "extra_head": '<meta name="naver-site-verification" content="645029b859e5e910ce6858ddd69a112d2f679209" />\n' + _JSONLD,
    "breadcrumb": [],
    "hero": _HERO,
}
