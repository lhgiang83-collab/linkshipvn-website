import os, glob, shutil, datetime, yaml, markdown
ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, 'public')
shutil.rmtree(OUT, ignore_errors=True)
shutil.copytree(os.path.join(ROOT, 'static'), OUT)
CATS = ['Dịch vụ hoàn thiện đơn hàng', 'Thị trường và chính sách', 'Tin Linkship']
def load_posts():
    posts = []
    for f in glob.glob(os.path.join(ROOT, 'content', 'tin-tuc', '*.md')):
        raw = open(f, encoding='utf-8').read()
        _, fm, body = raw.split('---', 2)
        m = yaml.safe_load(fm) or {}
        d = m.get('date')
        if isinstance(d, str):
            d = datetime.date.fromisoformat(d[:10])
        elif isinstance(d, datetime.datetime):
            d = d.date()
        img = str(m.get('image') or '').lstrip('/')
        img = img[len('assets/img/'):] if img.startswith('assets/img/') else img
        html = markdown.markdown(body, extensions=['tables', 'extra'])
        html = html.replace('<ul>', '<ul class="checks">').replace('<table>', '<table class="tbl">')
        posts.append(dict(slug=os.path.basename(f)[:-3], title=m.get('title', ''), date=d, cat=m.get('category', 'Tin Linkship'),
                          img=img or 'diem-gui.jpg', desc=m.get('description', ''), lead=m.get('lead', ''), html=html))
    posts.sort(key=lambda p: p['date'], reverse=True)
    return posts
POSTS = load_posts()
def dmy(d):
    return d.strftime('%d/%m/%Y')
SITE = 'https://linkshipvn.com.vn'
PHONE_SVG = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 01-2.2 2 19.8 19.8 0 01-8.6-3.1 19.5 19.5 0 01-6-6A19.8 19.8 0 012.1 4.2 2 2 0 014.1 2h3a2 2 0 012 1.7c.1.9.4 1.8.7 2.7a2 2 0 01-.5 2.1L8 9.8a16 16 0 006 6l1.3-1.3a2 2 0 012.1-.4c.9.3 1.8.6 2.7.7a2 2 0 011.7 2z"/></svg>'
SEARCH_SVG = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg>'

NAV = [('tra-cuu.html', 'Tra cứu'), ('diem-gui.html', 'Điểm gửi'), ('index.html#dich-vu', 'Dịch vụ'), ('tin-tuc.html', 'Tin tức'), ('index.html#cho-shop', 'Cho shop'), ('dai-ly.html', 'Làm đại lý')]

def head(title, desc, path):
    url = SITE + '/' + ('' if path == 'index.html' else path)
    return f'''<!doctype html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/img/og-image.jpg">
<meta property="og:locale" content="vi_VN">
<link rel="icon" type="image/png" href="favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:ital,wght@0,400;0,500;0,600;0,700;0,800;1,700;1,800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css">
</head>
<body>
<a class="skip" href="#main">Bỏ qua tới nội dung</a>
'''

def header(active):
    links = ''.join(f'<a href="{h}"{" aria-current=\"page\"" if h == active else ""}>{t}</a>' for h, t in NAV)
    return f'''<header class="hdr">
<div class="wrap">
<a class="brand" href="index.html" aria-label="Linkship – trang chủ"><img src="assets/img/logo-icon.png" alt="" width="56" height="34"><span>LINK<b>SHIP</b></span></a>
<nav class="nav" id="nav" aria-label="Menu chính">{links}</nav>
<div class="hdr-cta">
<a class="btn btn-line" href="tel:0949632525">Hotline 0949 632 525</a>
<a class="btn btn-orange" href="diem-gui.html">Gửi hàng ngay</a>
<button class="menu-btn" type="button" aria-label="Mở menu" aria-expanded="false" aria-controls="nav"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#0B5CAD" stroke-width="2.5" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
</div>
</div>
</header>
'''

FOOTER = '''<footer class="ftr">
<div class="wrap">
<div class="co">
<div class="logo">LINK<b>SHIP</b> <span style="font-weight:600;font-size:14px;color:#CFE0F3;font-style:italic">· Một điểm gửi – muôn kết nối</span></div>
<div style="color:#fff;font-weight:600;margin-top:10px">CÔNG TY CỔ PHẦN THƯƠNG MẠI DỊCH VỤ LINKSHIP VIỆT NAM</div>
<div>Mã số doanh nghiệp: 0111730160 do Sở Tài chính Hà Nội cấp ngày 14/12/2026</div>
<div>Số 1323 đường Giải Phóng, Phường Hoàng Mai, Thành phố Hà Nội</div>
</div>
<div class="col"><div class="ttl">Liên hệ</div><div><a href="tel:0949632525">0949 632 525</a></div><div><a href="mailto:linkshipvn@gmail.com">linkshipvn@gmail.com</a></div><div><a href="https://zalo.me/0949632525" target="_blank" rel="noopener">Zalo Linkship</a></div></div>
<div class="col"><div class="ttl">Chăm sóc khách hàng</div><div><a href="tra-cuu.html">Tra cứu đơn hàng</a></div><div><a href="diem-gui.html">Tìm điểm gửi</a></div><div><a href="tin-tuc.html">Tin tức và hướng dẫn</a></div><div><a href="cap-nhat-don-gia.html">Cập nhật đơn giá</a></div><div><a href="index.html#hoi-dap">Câu hỏi thường gặp</a></div><div><a href="dai-ly.html">Đăng ký làm đại lý</a></div></div>
</div>
<div class="copy"><div class="wrap">© <span id="year">2026</span> Công ty Cổ phần Thương mại Dịch vụ Linkship Việt Nam</div></div>
</footer>
<div class="float">
<a href="https://zalo.me/0949632525" target="_blank" rel="noopener" aria-label="Nhắn Zalo cho Linkship" style="background:#0B5CAD">Zalo</a>
<a href="tel:0949632525" aria-label="Gọi hotline 0949 632 525" style="background:#EA6A0C">''' + PHONE_SVG + '''</a>
</div>
<script src="assets/js/main.js"></script>
</body>
</html>
'''

def track_form(fid, out, big=True):
    return f'''<form class="track" data-out="{out}" novalidate>
<div class="row">
<label class="sr" for="{fid}">Mã vận đơn</label>
<input class="field" id="{fid}" name="code" type="text" autocomplete="off" placeholder="Nhập tối đa 10 mã vận đơn, cách nhau bằng dấu phẩy">
<button class="btn btn-orange" type="submit" style="min-height:60px;padding:0 32px;font-size:18px">{SEARCH_SVG}Tra cứu</button>
</div>
<div class="hint"><span>Không cần đăng nhập</span><span>Tra mọi đơn gửi tại điểm Linkship, bất kể hãng</span><a href="index.html#hoi-dap">Mã vận đơn nằm ở đâu?</a></div>
</form>'''

def page(path, title, desc, active, body):
    html = head(title, desc, path) + header(active) + '<main id="main">\n' + body + '\n</main>\n' + FOOTER
    open(os.path.join(OUT, path), 'w').write(html)

# ---------- index ----------
NEEDS = [
 ('Tôi muốn gửi hàng', 'Mang hàng tới điểm gần nhất, nhân viên cân, báo cước và tạo đơn tại quầy.', 'Tìm điểm gửi', 'diem-gui.html', 'M21 8l-9-5-9 5 9 5 9-5zM3 8v8l9 5 9-5V8M12 13v8'),
 ('Tôi đang chờ nhận hàng', 'Không ở nhà khi shipper tới? Nhận tại điểm Linkship bằng mã OTP.', 'Xem điểm nhận', 'diem-gui.html', 'M3 9l1-5h16l1 5M4 9v11h16V9M9 20v-6h6v6'),
 ('Tôi cần trả hàng', 'Gửi lại hàng đổi trả cho shop hoặc sàn thương mại điện tử ngay tại quầy.', 'Tìm điểm trả hàng', 'diem-gui.html', 'M9 14L4 9l5-5M4 9h11a5 5 0 010 10h-3'),
 ('Đơn có vấn đề', 'Hàng chậm, thất lạc hoặc hư hỏng: gọi tổng đài, Linkship xử lý cùng hãng.', 'Gọi 0949 632 525', 'tel:0949632525', 'M12 9v4M12 17h.01M10.3 3.9L1.8 18a2 2 0 001.7 3h17a2 2 0 001.7-3L13.7 3.9a2 2 0 00-3.4 0z'),
]
ICOL = [('#0B5CAD', '#FFFFFF', 'rgba(11,92,173,.30)'), ('#EA6A0C', '#FFFFFF', 'rgba(234,106,12,.30)'), ('#FFC20E', '#1F2937', 'rgba(255,194,14,.40)'), ('#0B2E55', '#FFC20E', 'rgba(11,46,85,.30)')]
needs = ''.join(f'<a class="card" href="{h}"><div class="bd"><span class="ico" style="background:{ICOL[k][0]};box-shadow:0 10px 24px {ICOL[k][2]}"><svg width="38" height="38" viewBox="0 0 24 24" fill="none" stroke="{ICOL[k][1]}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{ic}"/></svg></span><h3>{t}</h3><p>{d}</p><span class="more">{c} →</span></div></a>' for k, (t, d, c, h, ic) in enumerate(NEEDS))
SERV = [('gui-hang-tai-quay.jpg', 'Gửi hàng tại quầy', 'Cân, báo cước, đóng gói và tạo đơn ngay tại điểm.'),
        ('nhan-hang-tai-diem.jpg', 'Nhận hàng hộ', 'Hàng được giữ tại điểm, nhận bằng mã OTP khi bạn tiện.'),
        ('boc-xep-hang-hoan.jpg', 'Trả hàng sàn TMĐT', 'Gửi hàng đổi trả cho shop hoặc sàn ngay gần nhà.'),
        ('thu-gom.jpg', 'Thu gom cho shop', 'Lấy hàng tận shop, đối soát COD có báo cáo từng đơn.')]
serv = ''.join(f'<div class="card"><img class="short" src="assets/img/{i}" alt="{t}" width="1200" height="900"><div class="bd"><h3>{t}</h3><p>{d}</p></div></div>' for i, t, d in SERV)
GAL = [('can-va-cuoc.jpg', 'Đóng gói tại quầy', 'Cân, dán nhãn và đóng gói ngay khi bạn gửi'),
       ('tra-cuu-van-don.jpg', 'Đội thu gom cho shop', 'Lấy hàng tận shop trong bán kính gần điểm'),
       ('doi-xe.jpg', 'Trung chuyển hằng ngày', 'Hàng từ các điểm được chuyển tới hãng vận chuyển')]
gal = ''.join(f'<figure class="card" style="margin:0"><img src="assets/img/{i}" alt="{t}" width="1200" height="900"><figcaption class="bd"><h3>{t}</h3><p>{d}</p></figcaption></figure>' for i, t, d in GAL)
NEWS = [('diem-gui.jpg', 'Tháng 1/2027', 'Khai trương 20 điểm gửi Linkship đầu tiên tại Hà Nội', 'diem-gui.html'),
        ('doi-xe.jpg', 'Quý 1/2027', 'Mở rộng lên 50 điểm gửi, nhận và trả hàng trên toàn thành phố', 'diem-gui.html'),
        ('quay.jpg', 'Đang nhận đăng ký', 'Tuyển cửa hàng làm đại lý điểm gửi Linkship tại Hà Nội', 'dai-ly.html')]
news = ''.join(f'<a class="card" href="{h}"><img class="short" src="assets/img/{i}" alt="" width="1200" height="900"><div class="bd"><span style="font-size:13px;color:#B45309;font-weight:700">{d}</span><h3>{t}</h3></div></a>' for i, d, t, h in NEWS)
FAQ = [('Mã vận đơn nằm ở đâu?', 'Mã in trên biên nhận Linkship đưa khi bạn gửi hàng, hoặc trong tin nhắn Zalo/SMS gửi tới số điện thoại của bạn. Người nhận có thể hỏi người gửi hoặc xem trong đơn trên sàn.'),
       ('Vì sao tra cứu không ra kết quả?', 'Đơn vừa tạo cần một thời gian để hệ thống của hãng cập nhật. Kiểm tra lại mã không có khoảng trắng; nếu vẫn không thấy, gọi 0949 632 525 hoặc nhắn Zalo kèm mã.'),
       ('Nhận hàng tại điểm cần mang gì?', 'Mang mã nhận hàng (OTP) gửi qua tin nhắn và giấy tờ tùy thân nếu đơn có giá trị cao. Thời hạn giữ hàng tại điểm được ghi trong tin nhắn báo hàng tới.'),
       ('Điểm Linkship mở cửa giờ nào?', 'Giờ mở cửa của từng điểm hiển thị ở trang Điểm gửi. Các điểm mở cả thứ Bảy và Chủ nhật.'),
       ('Hàng hư hỏng, thất lạc thì xử lý thế nào?', 'Báo cho Linkship càng sớm càng tốt kể từ khi nhận hàng, kèm ảnh kiện hàng và mã vận đơn. Mức bồi thường theo chính sách của hãng vận chuyển và chính sách của Linkship.')]
faq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ)
ARROW = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg>'
GUIDES = [('huong-dan-gui-hang.html','Gửi hàng tại điểm Linkship','5 bước từ lúc mang hàng tới quầy đến khi cầm biên nhận.','M21 8l-9-5-9 5 9 5 9-5zM3 8v8l9 5 9-5V8M12 13v8'),('huong-dan-nhan-hang.html','Nhận hàng tại điểm bằng mã OTP','Chọn nhận tại điểm, nhận tin báo và lấy hàng khi tiện.','M3 9l1-5h16l1 5M4 9v11h16V9M9 20v-6h6v6'),('huong-dan-tra-cuu.html','Tra cứu vận đơn','Tìm mã, đọc từng trạng thái và việc cần làm khi đơn có vấn đề.','M11 4a7 7 0 100 14 7 7 0 000-14zM20 20l-3.5-3.5'),('cap-nhat-don-gia.html','Cập nhật đơn giá','Cách tính cước và nơi đăng mọi thay đổi giá có ngày hiệu lực.','M12 2v20M17 6H9.5a3.5 3.5 0 000 7h5a3.5 3.5 0 010 7H6')]
GIMG = {'huong-dan-gui-hang.html': 'gui-hang-tai-quay.jpg', 'huong-dan-nhan-hang.html': 'nhan-hang-tai-diem.jpg', 'huong-dan-tra-cuu.html': 'tra-cuu-van-don.jpg', 'cap-nhat-don-gia.html': 'can-va-cuoc.jpg'}
def ncard(img, cat, meta, t, h, d=''):
    m = (' · ' + meta) if meta else ''
    dd = f'<p>{d}</p>' if d else ''
    return f'<a class="card" href="{h}"><img class="short" src="assets/img/{img}" alt="" width="1200" height="900"><div class="bd"><span style="font-size:13px;color:#B45309;font-weight:700">{cat}{m}</span><h3>{t}</h3>{dd}</div></a>'
guides = ''.join(ncard(GIMG[h], 'Cập nhật đơn giá' if h.startswith('cap') else 'Hướng dẫn', '', t, h, d) for h, t, d, ic in GUIDES)
_used = {'diem-gui.jpg', 'shipper.jpg', 'cua-hang-dai-ly.jpg'} | {g[0] for g in GAL} | {x[0] for x in SERV}
home_news = ''.join(ncard(p['img'], p['cat'], '', p['title'], p['slug'] + '.html', p['desc']) for p in [q for q in POSTS if q['img'] not in _used][:4])
index = f'''<section class="banner" aria-label="Khu vực quảng cáo"><div class="wrap">
<div class="slider" aria-roledescription="carousel">
<div class="slide s-blue on" aria-label="1 trên 3"><div class="txt"><span class="tag" style="background:#FFC20E;color:#1F2937">Khai trương</span><h2>Linkship khai trương 20 điểm gửi tại Hà Nội</h2><p>Từ tháng 1/2027, gửi hàng ngay tại quầy gần nhà, mở cửa cả cuối tuần.</p><a class="btn btn-orange" style="align-self:flex-start" href="diem-gui.html">Tìm điểm gần tôi</a></div><img src="assets/img/diem-gui.jpg" alt="Điểm gửi Linkship" width="1200" height="900"></div>
<div class="slide s-orange" aria-label="2 trên 3"><div class="txt"><span class="tag" style="background:#FFC20E;color:#1F2937">Cho shop online</span><h2>Giá cước theo sản lượng cho shop</h2><p>Thu gom tận shop, đối soát COD có báo cáo từng đơn. Liên hệ để nhận báo giá.</p><a class="btn btn-white" style="align-self:flex-start;color:#C9580A" href="#cho-shop">Nhận báo giá</a></div><img src="assets/img/shipper.jpg" alt="Shipper Linkship thu gom hàng" width="1200" height="900"></div>
<div class="slide s-yellow" aria-label="3 trên 3"><div class="txt"><span class="tag" style="background:#0B5CAD;color:#fff">Tuyển đại lý</span><h2>Biến cửa hàng của bạn thành điểm gửi hàng</h2><p>Hưởng hoa hồng từng đơn, Linkship lo biển hiệu, phần mềm và đào tạo.</p><a class="btn btn-blue" style="align-self:flex-start" href="dai-ly.html">Đăng ký làm đại lý</a></div><img src="assets/img/cua-hang-dai-ly.jpg" alt="Quầy nhận hàng Linkship" width="1200" height="900"></div>
<div class="dots"><button type="button" aria-label="Banner 1"></button><button type="button" aria-label="Banner 2"></button><button type="button" aria-label="Banner 3"></button></div>
<button class="next" type="button" aria-label="Banner tiếp theo">{ARROW}</button>
</div></div></section>

<section class="hero"><div class="wrap">
<h1>Đơn hàng của bạn đang ở đâu?</h1>
<p class="lead">Nhập mã vận đơn để xem hành trình. Một ô tra cứu cho mọi đơn gửi tại điểm Linkship.</p>
<div class="trk">
<div class="tabs" role="tablist" aria-label="Tra cứu">
<button type="button" role="tab" id="t1" aria-selected="true" aria-controls="p1">Tra cứu đơn hàng</button>
<button type="button" role="tab" id="t2" aria-selected="false" aria-controls="p2">Tìm điểm gửi</button>
</div>
<div class="panel" id="p1" role="tabpanel" aria-labelledby="t1">{track_form('code', 'out1')}</div>
<div class="panel" id="p2" role="tabpanel" aria-labelledby="t2" hidden>
<div class="row"><label class="sr" for="ward">Phường/xã</label><input class="field" id="ward" type="text" placeholder="Nhập phường/xã của bạn, ví dụ Hoàng Mai"><a class="btn btn-orange" href="diem-gui.html" style="min-height:60px;padding:0 32px;font-size:18px">Tìm điểm</a></div>
<div class="hint">Xem bản đồ và danh sách điểm ở trang <a href="diem-gui.html">Điểm gửi</a>.</div>
</div>
</div>
<div id="out1" aria-live="polite"></div>
</div></section>

<section class="sec"><div class="wrap"><h2 class="sec-title">Bạn cần gì hôm nay?</h2><div class="grid">{needs}</div></div></section>

<section class="sec" aria-label="Mạng lưới Linkship"><div class="wrap"><div class="stats">
<div class="st"><span class="st-ico"><svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="#0B2E55" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21s-7-6.2-7-11a7 7 0 0114 0c0 4.8-7 11-7 11zM12 12.5a2.5 2.5 0 100-5 2.5 2.5 0 000 5z"/></svg></span><div><b>50+</b><span>điểm giao/nhận tại Hà Nội</span></div></div><div class="st"><span class="st-ico"><svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="#0B2E55" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 22a10 10 0 100-20 10 10 0 000 20zM12 6v6l4 2"/></svg></span><div><b>7/7</b><span>hoạt động liên tục, cả cuối tuần</span></div></div><div class="st"><span class="st-ico"><svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="#0B2E55" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 22a10 10 0 100-20 10 10 0 000 20zM12 17a5 5 0 100-10 5 5 0 000 10zM12 13a1 1 0 100-2 1 1 0 000 2z"/></svg></span><div><b>1</b><span>điểm chạm gửi, nhận, trả hàng</span></div></div>
</div></div></section>

<section class="sec"><div class="wrap"><h2 class="sec-title">Linkship mỗi ngày</h2><div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(260px,1fr))">{gal}</div><p style="margin:12px 0 0;font-size:13px;color:#64748B">Hình ảnh trên website mang tính minh họa.</p></div></section>

<section class="sec" id="dich-vu"><div class="wrap"><h2 class="sec-title">Dịch vụ tại điểm Linkship</h2><div class="grid">{serv}</div></div></section>

<section class="sec"><div class="wrap"><div class="band">
<div style="flex:1 1 420px;min-width:0"><h2>Có điểm Linkship gần nhà bạn</h2><p>50 điểm tại Hà Nội trong Quý 1/2027. Gửi hàng, nhận hàng, trả hàng hoàn tại một quầy, mở cửa cả cuối tuần.</p></div>
<a class="btn btn-yellow" href="diem-gui.html">Xem điểm gửi</a>
</div></div></section>



<section class="sec"><div class="wrap"><div class="zalo">
<div style="flex:1 1 460px;min-width:0"><h2>Hỏi Linkship qua Zalo</h2><p>Nhắn Zalo để hỏi hành trình đơn, giờ mở cửa của điểm gần bạn hoặc đặt lịch thu gom cho shop.</p></div>
<a class="btn btn-blue" href="https://zalo.me/0949632525" target="_blank" rel="noopener">Nhắn Zalo 0949 632 525</a>
</div></div></section>

<section class="sec" id="tin-tuc"><div class="wrap"><div style="display:flex;justify-content:space-between;align-items:end;gap:16px;flex-wrap:wrap"><h2 class="sec-title">Tin tức</h2><a href="tin-tuc.html" style="font-weight:700">Xem tất cả tin →</a></div><div class="grid">{home_news}</div></div></section>

<section class="sec" id="hoi-dap"><div class="wrap"><h2 class="sec-title">Câu hỏi thường gặp</h2><div style="margin-top:12px">{faq}</div></div></section>

<section class="duo" id="cho-shop"><div class="wrap">
<div class="box"><h3>Bạn bán hàng online?</h3><p>Giá theo sản lượng, thu gom tận shop, đối soát COD có báo cáo từng đơn.</p><a class="btn btn-orange" href="https://zalo.me/0949632525" target="_blank" rel="noopener">Nhận báo giá cho shop</a></div>
<div class="box"><h3>Có mặt bằng, muốn làm điểm gửi?</h3><p>Hưởng hoa hồng từng đơn và thêm khách tới cửa hàng mỗi ngày.</p><a class="btn btn-blue" href="dai-ly.html">Đăng ký làm đại lý</a></div>
</div></section>'''
page('index.html', 'Linkship – Một điểm gửi, muôn kết nối | Điểm gửi hàng tại Hà Nội', 'Linkship: mạng lưới điểm gửi, nhận và trả hàng tại Hà Nội. Tra cứu đơn, tìm điểm gửi gần nhà, thu gom cho shop online.', 'index.html', index)

# ---------- tra cuu ----------
tracuu = f'''<section class="hero"><div class="wrap">
<h1>Tra cứu vận đơn</h1>
<p class="lead">Một ô cho mọi đơn gửi tại điểm Linkship. Nhập tối đa 10 mã, cách nhau bằng dấu phẩy.</p>
<div class="trk"><div class="panel">{track_form('code2', 'out2')}</div></div>
<div id="out2" aria-live="polite"></div>
</div></section>
<section class="sec"><div class="wrap two">
<div><h2 class="sec-title">Tìm mã vận đơn ở đâu</h2><ul class="checks"><li>Trên biên nhận Linkship đưa khi bạn gửi hàng</li><li>Trong tin nhắn Zalo hoặc SMS báo đơn</li><li>Trong chi tiết đơn trên sàn thương mại điện tử</li></ul></div>
<div><h2 class="sec-title">Cần hỗ trợ ngay?</h2><p style="color:#475569">Gọi tổng đài hoặc nhắn Zalo kèm mã vận đơn, nhân viên Linkship sẽ kiểm tra cùng hãng vận chuyển.</p><div style="display:flex;gap:10px;flex-wrap:wrap"><a class="btn btn-orange" href="tel:0949632525">Gọi 0949 632 525</a><a class="btn btn-line" href="https://zalo.me/0949632525" target="_blank" rel="noopener">Nhắn Zalo</a></div></div>
</div></section>'''
page('tra-cuu.html', 'Tra cứu vận đơn | Linkship', 'Tra cứu hành trình đơn hàng gửi tại điểm Linkship, tối đa 10 mã vận đơn một lần.', 'tra-cuu.html', tracuu)

# ---------- diem gui ----------
MAP = 'https://www.google.com/maps?q=1323+%C4%90%C6%B0%E1%BB%9Dng+Gi%E1%BA%A3i+Ph%C3%B3ng%2C+Ho%C3%A0ng+Mai%2C+H%C3%A0+N%E1%BB%99i&output=embed'
diemgui = f'''<section class="page-hero"><div class="wrap">
<div class="txt"><p class="eyebrow">Điểm gửi Linkship</p><h1>Tìm điểm Linkship <span>gần bạn</span></h1>
<p>20 điểm đầu tiên khai trương trong tháng 1/2027, đủ 50 điểm tại Hà Nội trong Quý 1/2027. Danh sách địa chỉ và giờ mở cửa từng điểm sẽ được đăng tại trang này ngay khi điểm hoạt động.</p>
<div style="display:flex;gap:10px;flex-wrap:wrap;margin-top:22px"><a class="btn btn-orange" href="https://zalo.me/0949632525" target="_blank" rel="noopener">Nhắn Zalo hỏi điểm gần nhất</a><a class="btn btn-line" href="tel:0949632525">Gọi 0949 632 525</a></div></div>
<img src="assets/img/diem-gui.jpg" alt="Điểm gửi Linkship" width="1200" height="900">
</div></section>
<section class="sec"><div class="wrap">
<h2 class="sec-title">Mỗi điểm Linkship làm được gì</h2>
<div class="grid">
<div class="card"><div class="bd"><h3>Gửi hàng</h3><p>Cân, báo cước, đóng gói và tạo đơn tại quầy.</p></div></div>
<div class="card"><div class="bd"><h3>Nhận hàng tại quầy</h3><p>Hàng được giữ tại điểm, nhận bằng mã OTP.</p></div></div>
<div class="card"><div class="bd"><h3>Trả hàng hoàn</h3><p>Gửi hàng đổi trả cho shop hoặc sàn thương mại điện tử.</p></div></div>
<div class="card"><div class="bd"><h3>Mở cửa 7/7</h3><p>Phục vụ cả thứ Bảy và Chủ nhật.</p></div></div>
</div></div></section>
<section class="sec"><div class="wrap">
<h2 class="sec-title">Văn phòng Linkship</h2>
<p style="color:#475569">Số 1323 đường Giải Phóng, Phường Hoàng Mai, Thành phố Hà Nội</p>
<iframe loading="lazy" class="map" title="Bản đồ văn phòng Linkship" src="{MAP}" referrerpolicy="no-referrer-when-downgrade"></iframe>
</div></section>
<div style="height:56px"></div>'''
page('diem-gui.html', 'Điểm gửi Linkship tại Hà Nội | Gửi, nhận, trả hàng', 'Tìm điểm Linkship gần bạn: gửi hàng, nhận hàng bằng mã OTP, trả hàng sàn thương mại điện tử, mở cửa 7/7.', 'diem-gui.html', diemgui)

# ---------- dai ly ----------
daily = '''<section class="page-hero"><div class="wrap">
<div class="txt"><p class="eyebrow">Đại lý ủy quyền Linkship</p><h1>Biến cửa hàng của bạn thành <span>điểm gửi hàng</span></h1>
<p>Thêm thu nhập trên từng đơn, thêm khách ghé cửa hàng mỗi ngày. Linkship lo biển hiệu, phần mềm, đào tạo và kết nối với các hãng vận chuyển.</p>
<a class="btn btn-orange" style="margin-top:22px" href="#dang-ky">Đăng ký ngay</a></div>
<img src="assets/img/quay.jpg" alt="Quầy nhận gửi hàng tại điểm Linkship" width="1200" height="900">
</div></section>
<section class="sec"><div class="wrap"><h2 class="sec-title">Đại lý nhận được gì</h2><div class="grid">
<div class="card"><div class="bd"><h3>Hoa hồng từng đơn</h3><p>Hưởng hoa hồng cho mỗi đơn gửi, đơn nhận tại quầy và đơn hoàn. Biểu hoa hồng được gửi khi tư vấn.</p></div></div>
<div class="card"><div class="bd"><h3>Thêm khách tới cửa hàng</h3><p>Người tới gửi, nhận hàng cũng là khách mua hàng của bạn.</p></div></div>
<div class="card"><div class="bd"><h3>Phần mềm và đào tạo</h3><p>Ứng dụng tạo đơn, quét mã, đối soát; đào tạo quy trình chuẩn trước khi mở.</p></div></div>
<div class="card"><div class="bd"><h3>Biển hiệu và vật tư</h3><p>Linkship cung cấp biển nhận diện, kệ và vật tư theo chuẩn điểm gửi.</p></div></div>
</div></div></section>
<section class="sec"><div class="wrap two">
<div><h2 class="sec-title">Điều kiện tham gia</h2><ul class="checks"><li>Mặt bằng mặt tiền tại Hà Nội, có chỗ để kệ hàng và quầy tiếp khách</li><li>Mở cửa hằng ngày, cả cuối tuần, theo giờ thỏa thuận trong hợp đồng</li><li>Có hộ kinh doanh hoặc doanh nghiệp, ký hợp đồng đại lý ủy quyền</li><li>Ký quỹ bảo đảm theo hợp đồng đại lý</li></ul></div>
<div><h2 class="sec-title">Quy trình mở điểm</h2><ol class="steps"><li>Đăng ký và nhận cuộc gọi tư vấn</li><li>Linkship khảo sát mặt bằng</li><li>Ký hợp đồng đại lý ủy quyền</li><li>Lắp biển, đào tạo, nghiệm thu</li><li>Khai trương và nhận đơn</li></ol></div>
</div></section>
<section class="sec" id="dang-ky"><div class="wrap"><div class="formbox">
<div class="intro"><h2>Đăng ký làm đại lý</h2><p>Để lại thông tin, đội phát triển mạng lưới của Linkship sẽ gọi lại cho bạn. Hoặc gọi trực tiếp 0949 632 525.</p><div id="reg-out" aria-live="polite"></div></div>
<form id="reg" novalidate>
<label>Họ và tên<input name="name" type="text" autocomplete="name" required></label>
<label>Số điện thoại<input name="phone" type="tel" autocomplete="tel" required></label>
<label class="full">Địa chỉ mặt bằng<input name="addr" type="text" autocomplete="street-address"></label>
<label class="full">Bạn đang kinh doanh gì?<input name="biz" type="text" placeholder="Ví dụ: tạp hóa, văn phòng phẩm, điện thoại"></label>
<button class="btn btn-orange full" type="submit">Gửi đăng ký</button>
</form>
</div></div></section>
<div style="height:56px"></div>'''
page('dai-ly.html', 'Làm đại lý điểm gửi Linkship | Hoa hồng từng đơn', 'Đăng ký biến cửa hàng của bạn thành điểm gửi Linkship: hoa hồng từng đơn, biển hiệu, phần mềm và đào tạo.', 'dai-ly.html', daily)


def article(path, title, desc, lead, body, img=None, cat='Hướng dẫn'):
    pic = f'<img src="assets/img/{img}" alt="" width="1200" height="900" style="width:100%;border-radius:16px;aspect-ratio:16/9;object-fit:cover;margin:24px 0 8px">' if img else ''
    html = f"""<section class="page-hero"><div class="wrap" style="display:block;padding-top:40px;padding-bottom:40px">
<p class="eyebrow"><a href="tin-tuc.html" style="color:#B45309;text-decoration:none">Tin tức</a> · {cat}</p>
<h1 style="font-size:40px">{title}</h1><p style="max-width:760px">{lead}</p></div></section>
<article class="wrap article">{pic}{body}
<div class="help-box"><b>Cần hỗ trợ thêm?</b> Gọi <a href="tel:0949632525">0949 632 525</a> hoặc <a href="https://zalo.me/0949632525" target="_blank" rel="noopener">nhắn Zalo Linkship</a>.</div>
<p><a href="tin-tuc.html">← Tất cả tin tức</a></p></article>"""
    page(path, title + ' | Linkship', desc, 'tin-tuc.html', html)

article('huong-dan-gui-hang.html', 'Gửi hàng tại điểm Linkship', 'Hướng dẫn gửi hàng tại điểm Linkship: chuẩn bị, đóng gói, cân và báo cước, nhận biên nhận có mã vận đơn.',
 'Mang hàng tới điểm Linkship gần nhất, nhân viên lo phần còn lại. Bạn nhận biên nhận có mã vận đơn để theo dõi đơn.',
 """<h2>Các bước gửi hàng</h2><ol class="steps">
<li><div><b>Chuẩn bị thông tin người nhận</b><br>Họ tên, số điện thoại và địa chỉ đầy đủ (số nhà, đường, phường/xã, tỉnh/thành).</div></li>
<li><div><b>Mang hàng tới điểm</b><br>Tìm điểm gần nhất ở trang <a href="diem-gui.html">Điểm gửi</a>. Các điểm mở cả thứ Bảy và Chủ nhật.</div></li>
<li><div><b>Đóng gói và kiểm tra hàng</b><br>Nhân viên kiểm tra hàng, hỗ trợ đóng gói chắc chắn và dán nhãn.</div></li>
<li><div><b>Cân, báo cước và chọn dịch vụ</b><br>Nhân viên cân hàng, báo cước của hãng vận chuyển và thời gian dự kiến. Nếu gửi thu hộ (COD), báo số tiền cần thu.</div></li>
<li><div><b>Thanh toán và nhận biên nhận</b><br>Biên nhận ghi mã vận đơn. Giữ biên nhận hoặc chụp lại để <a href="huong-dan-tra-cuu.html">tra cứu đơn</a>.</div></li></ol>
<h2>Lưu ý khi gửi</h2><ul class="checks">
<li>Không gửi hàng cấm gửi theo quy định pháp luật về bưu chính và quy định của hãng vận chuyển. Nhân viên có thể từ chối nhận hàng không đúng quy định.</li>
<li>Hàng giá trị cao, dễ vỡ hoặc chất lỏng: báo nhân viên để được đóng gói và khai giá phù hợp.</li>
<li>Kiểm tra kỹ số điện thoại người nhận trước khi xác nhận: hãng dùng số này để giao và báo hàng tới.</li></ul>""", 'gui-hang-tai-quay.jpg')

article('huong-dan-nhan-hang.html', 'Nhận hàng tại điểm bằng mã OTP', 'Hướng dẫn nhận hàng tại điểm Linkship bằng mã OTP: khi nào hàng tới, cần mang gì, thời hạn giữ hàng.',
 'Không ở nhà khi shipper tới? Chọn nhận tại điểm Linkship gần nhà và lấy hàng khi bạn tiện.',
 """<h2>Các bước nhận hàng</h2><ol class="steps">
<li><div><b>Chọn nhận tại điểm</b><br>Khi đặt hàng hoặc khi shipper liên hệ, chọn giao tới điểm Linkship gần bạn.</div></li>
<li><div><b>Nhận tin báo hàng tới</b><br>Khi hàng về điểm, bạn nhận tin nhắn kèm mã nhận hàng (OTP) và thời hạn giữ hàng.</div></li>
<li><div><b>Tới điểm và đọc mã OTP</b><br>Mang theo mã OTP; với đơn giá trị cao, mang thêm giấy tờ tùy thân.</div></li>
<li><div><b>Kiểm tra và nhận hàng</b><br>Kiểm tra bên ngoài kiện hàng trước khi ký nhận. Nếu kiện móp, rách, báo ngay nhân viên để lập biên bản.</div></li></ol>
<h2>Lưu ý</h2><ul class="checks">
<li>Hàng được giữ tại điểm trong thời hạn ghi ở tin nhắn; quá hạn, hàng được trả về theo quy định của hãng vận chuyển.</li>
<li>Không chia sẻ mã OTP cho người không được bạn nhờ nhận hộ.</li>
<li>Muốn nhờ người khác nhận, gửi cho họ mã OTP và báo trước cho điểm qua Zalo.</li></ul>""", 'nhan-hang-tai-diem.jpg')

article('huong-dan-tra-cuu.html', 'Tra cứu vận đơn', 'Hướng dẫn tra cứu vận đơn trên website Linkship: tìm mã ở đâu, ý nghĩa từng trạng thái, việc cần làm khi đơn có vấn đề.',
 'Một ô tra cứu cho mọi đơn gửi tại điểm Linkship, dù đơn do hãng nào vận chuyển.',
 """<h2>Cách tra cứu</h2><ol class="steps">
<li><div><b>Tìm mã vận đơn</b><br>Mã in trên biên nhận khi gửi hàng, trong tin nhắn Zalo/SMS báo đơn, hoặc trong chi tiết đơn trên sàn thương mại điện tử.</div></li>
<li><div><b>Nhập mã</b><br>Vào trang <a href="tra-cuu.html">Tra cứu</a> hoặc ô tra cứu ở trang chủ. Có thể nhập tối đa 10 mã, cách nhau bằng dấu phẩy.</div></li>
<li><div><b>Xem hành trình</b><br>Kết quả hiện trạng thái mới nhất và các mốc trước đó.</div></li></ol>
<h2>Ý nghĩa các trạng thái</h2>
<table class="tbl"><thead><tr><th>Trạng thái</th><th>Nghĩa là</th></tr></thead><tbody>
<tr><td>Đã nhận hàng tại điểm</td><td>Điểm Linkship đã nhận hàng gửi của bạn.</td></tr>
<tr><td>Đã giao cho hãng vận chuyển</td><td>Hàng đã bàn giao cho bưu tá của hãng.</td></tr>
<tr><td>Đang vận chuyển</td><td>Hàng đang trên đường tới người nhận.</td></tr>
<tr><td>Giao chưa thành công, sẽ giao lại</td><td>Shipper chưa giao được; bạn có thể chọn giao lại hoặc nhận tại điểm.</td></tr>
<tr><td>Hàng đã tới điểm, chờ nhận</td><td>Hàng đang chờ ở điểm Linkship, mang mã OTP tới nhận.</td></tr>
<tr><td>Đã giao thành công</td><td>Người nhận đã nhận hàng.</td></tr>
<tr><td>Đang hoàn / Đã hoàn về người gửi</td><td>Hàng không giao được và đang hoặc đã trả lại người gửi.</td></tr>
<tr><td>Đã hủy</td><td>Đơn đã hủy theo yêu cầu.</td></tr></tbody></table>
<h2>Khi đơn có vấn đề</h2><ul class="checks">
<li>Không tìm thấy mã: kiểm tra lại mã không có khoảng trắng; đơn vừa tạo cần một thời gian để hệ thống cập nhật.</li>
<li>Đơn lâu không đổi trạng thái hoặc hàng hư hỏng: nhắn Zalo hoặc gọi tổng đài kèm mã vận đơn, Linkship làm việc với hãng giúp bạn.</li></ul>""", 'tra-cuu-van-don.jpg')

article('cap-nhat-don-gia.html', 'Cập nhật đơn giá', 'Cách Linkship tính cước gửi hàng và nơi công bố mọi thay đổi đơn giá kèm ngày hiệu lực.',
 'Mọi thay đổi đơn giá được đăng tại trang này kèm ngày hiệu lực, trước khi áp dụng tại các điểm.',
 """<h2>Cước gửi hàng được tính thế nào</h2><ul class="checks">
<li><b>Hãng vận chuyển và dịch vụ</b> bạn chọn (tiêu chuẩn, nhanh…).</li>
<li><b>Khối lượng</b>: lấy số lớn hơn giữa cân nặng thực tế và khối lượng quy đổi theo kích thước kiện.</li>
<li><b>Nơi nhận</b>: nội tỉnh, nội vùng hoặc liên vùng.</li>
<li><b>Dịch vụ cộng thêm</b> nếu có: thu hộ (COD), khai giá, đóng gói.</li></ul>
<p>Nhân viên báo cước chính xác tại quầy trước khi bạn xác nhận gửi. Shop gửi nhiều đơn được báo giá theo sản lượng: <a href="https://zalo.me/0949632525" target="_blank" rel="noopener">nhắn Zalo để nhận báo giá</a>.</p>
<h2>Thông báo thay đổi đơn giá</h2>
<table class="tbl"><thead><tr><th>Ngày đăng</th><th>Nội dung</th><th>Hiệu lực từ</th></tr></thead><tbody>
<tr><td>17/12/2026</td><td>Linkship công bố trang thông báo đơn giá. Bảng giá áp dụng khi khai trương điểm gửi sẽ được đăng tại đây.</td><td>—</td></tr></tbody></table>""", 'can-va-cuoc.jpg', 'Cập nhật đơn giá')

for p in POSTS:
    article(p['slug'] + '.html', p['title'], p['desc'], f"Đăng ngày {dmy(p['date'])}. " + p['lead'], p['html'], p['img'], p['cat'])
NEWS2 = [('diem-gui.jpg', 'Tin Linkship', 'Tháng 1/2027', 'Khai trương 20 điểm gửi Linkship đầu tiên tại Hà Nội', 'diem-gui.html'),
         ('shipper.jpg', 'Tin Linkship', 'Quý 1/2027', 'Mở rộng lên 50 điểm gửi, nhận và trả hàng trên toàn thành phố', 'diem-gui.html'),
         ('cua-hang-dai-ly.jpg', 'Tin Linkship', 'Đang nhận đăng ký', 'Tuyển cửa hàng làm đại lý điểm gửi Linkship tại Hà Nội', 'dai-ly.html')]
cat_sections = ''
for c in CATS:
    ps = [p for p in POSTS if p['cat'] == c]
    if not ps:
        continue
    cards = ''.join(ncard(p['img'], c, dmy(p['date']), p['title'], p['slug'] + '.html', p['desc']) for p in ps)
    if c == 'Tin Linkship':
        continue
    cat_sections += f'<section class="sec"><div class="wrap"><h2 class="sec-title">{c}</h2><div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(280px,1fr))">{cards}</div></div></section>\n'
linkship_posts = ''.join(ncard(p['img'], 'Tin Linkship', dmy(p['date']), p['title'], p['slug'] + '.html', p['desc']) for p in POSTS if p['cat'] == 'Tin Linkship')
news_cards = linkship_posts + ''.join(ncard(i, c, m, t, h) for i, c, m, t, h in NEWS2)
page('tin-tuc.html', 'Tin tức | Linkship', 'Tin tức Linkship: hoạt động mạng lưới điểm gửi, hướng dẫn gửi nhận hàng, tra cứu vận đơn và cập nhật đơn giá.', 'tin-tuc.html',
 f"""<section class="page-hero"><div class="wrap" style="display:block;padding-top:40px;padding-bottom:40px"><p class="eyebrow">Tin tức</p><h1 style="font-size:40px">Tin tức <span>Linkship</span></h1><p style="max-width:760px">Hoạt động của mạng lưới điểm gửi, hướng dẫn sử dụng dịch vụ và thông báo đơn giá.</p></div></section>
{cat_sections}<section class="sec"><div class="wrap"><h2 class="sec-title">Hướng dẫn và đơn giá</h2><div class="grid">{guides}</div></div></section>
<section class="sec"><div class="wrap"><h2 class="sec-title">Tin Linkship</h2><div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(280px,1fr))">{news_cards}</div>
<p style="margin-top:24px">Xem thêm <a href="index.html#hoi-dap">câu hỏi thường gặp</a>.</p></div></section><div style="height:40px"></div>""")

# 404, robots, sitemap
page('404.html', 'Không tìm thấy trang | Linkship', 'Trang bạn tìm không tồn tại.', '', '<section class="hero"><div class="wrap"><h1>Không tìm thấy trang</h1><p class="lead">Trang bạn tìm không tồn tại hoặc đã được chuyển.</p><p style="margin-top:22px"><a class="btn btn-orange" href="index.html">Về trang chủ</a></p></div></section>')
open(os.path.join(OUT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n')
urls = ''.join(f'<url><loc>{SITE}/{p}</loc></url>' for p in ['', 'tra-cuu.html', 'diem-gui.html', 'dai-ly.html', 'tin-tuc.html', 'huong-dan-gui-hang.html', 'huong-dan-nhan-hang.html', 'huong-dan-tra-cuu.html', 'cap-nhat-don-gia.html', 'xu-huong-logistics-2027.html', 'thuong-mai-dien-tu-2026.html', ] + [p['slug'] + '.html' for p in POSTS])
open(os.path.join(OUT, 'sitemap.xml'), 'w').write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
print('ok')
