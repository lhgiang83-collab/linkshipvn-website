(function () {
  var HOTLINE = '0949 632 525';
  var EMAIL = 'linkshipvn@gmail.com';

  // mobile menu
  var mb = document.querySelector('.menu-btn'), nav = document.querySelector('.nav');
  if (mb && nav) mb.addEventListener('click', function () {
    var open = nav.classList.toggle('open');
    mb.setAttribute('aria-expanded', open ? 'true' : 'false');
  });

  // banner
  var slider = document.querySelector('.slider');
  if (slider) {
    var slides = slider.querySelectorAll('.slide'), dots = slider.querySelectorAll('.dots button'), cur = 0, timer = null;
    var show = function (i) {
      cur = (i + slides.length) % slides.length;
      slides.forEach(function (s, k) { s.classList.toggle('on', k === cur); });
      dots.forEach(function (d, k) { d.setAttribute('aria-current', k === cur ? 'true' : 'false'); });
      slider.classList.toggle('y', slides[cur].classList.contains('s-yellow'));
    };
    dots.forEach(function (d, k) { d.addEventListener('click', function () { show(k); restart(); }); });
    var nx = slider.querySelector('.next');
    if (nx) nx.addEventListener('click', function () { show(cur + 1); restart(); });
    var mq = window.matchMedia('(prefers-reduced-motion: reduce)');
    var restart = function () {
      if (timer) clearInterval(timer);
      timer = mq.matches ? null : setInterval(function () { show(cur + 1); }, 6000);
    };
    if (mq.addEventListener) mq.addEventListener('change', restart);
    slider.addEventListener('mouseenter', function () { if (timer) clearInterval(timer); timer = null; });
    slider.addEventListener('mouseleave', restart);
    show(0); restart();
  }

  // tabs
  document.querySelectorAll('[role=tablist]').forEach(function (tl) {
    var tabs = tl.querySelectorAll('[role=tab]');
    tabs.forEach(function (t) {
      t.addEventListener('click', function () {
        tabs.forEach(function (o) {
          var on = o === t;
          o.setAttribute('aria-selected', on ? 'true' : 'false');
          document.getElementById(o.getAttribute('aria-controls')).hidden = !on;
        });
      });
    });
  });

  // tracking: online lookup not live yet -> honest guidance
  document.querySelectorAll('form.track').forEach(function (f) {
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var inp = f.querySelector('[name=code]'), out = document.getElementById(f.dataset.out);
      var codes = (inp.value || '').split(/[\s,;]+/).filter(Boolean).slice(0, 10);
      if (!codes.length) {
        out.innerHTML = '<p class="err" role="alert">Vui lòng nhập mã vận đơn.</p>';
        inp.focus(); return;
      }
      var list = codes.map(function (c) { return c.replace(/[<>&"]/g, ''); }).join(', ');
      var msg = encodeURIComponent('Linkship ơi, tôi cần tra cứu đơn: ' + list);
      out.innerHTML =
        '<div class="notice" role="status"><h3>Đã ghi nhận ' + codes.length + ' mã: ' + list + '</h3>' +
        '<p>Tra cứu trực tuyến trên website sẽ mở khi các điểm Linkship đi vào hoạt động từ tháng 1/2027. ' +
        'Trong lúc chờ, nhắn Zalo hoặc gọi tổng đài, nhân viên Linkship sẽ báo hành trình đơn cho bạn.</p>' +
        '<div class="acts"><a class="btn btn-blue" href="https://zalo.me/0949632525" target="_blank" rel="noopener">Nhắn Zalo kèm mã</a>' +
        '<a class="btn btn-line" href="tel:0949632525">Gọi ' + HOTLINE + '</a>' +
        '<a class="btn btn-line" href="mailto:' + EMAIL + '?subject=' + encodeURIComponent('Tra cứu đơn hàng') + '&body=' + msg + '">Gửi email</a></div></div>';
    });
  });

  // agent registration -> email draft (no server yet)
  var reg = document.getElementById('reg');
  if (reg) reg.addEventListener('submit', function (e) {
    e.preventDefault();
    var v = function (n) { return (reg.elements[n].value || '').trim(); };
    if (!v('name') || !v('phone')) {
      document.getElementById('reg-out').innerHTML = '<p class="err" role="alert">Vui lòng nhập họ tên và số điện thoại.</p>';
      return;
    }
    var body = 'Đăng ký làm điểm gửi Linkship\n\nHọ và tên: ' + v('name') + '\nSố điện thoại: ' + v('phone') +
      '\nĐịa chỉ mặt bằng: ' + v('addr') + '\nĐang kinh doanh: ' + v('biz');
    window.location.href = 'mailto:' + EMAIL + '?subject=' + encodeURIComponent('Đăng ký đại lý điểm gửi – ' + v('name')) + '&body=' + encodeURIComponent(body);
    document.getElementById('reg-out').innerHTML =
      '<p role="status" style="margin:0;color:#fff;font-weight:600">Ứng dụng email của bạn đã mở sẵn thư đăng ký, bấm Gửi để hoàn tất. ' +
      'Không mở được email? Gọi ' + HOTLINE + ' hoặc <a style="color:#FFC20E" href="https://zalo.me/0949632525" target="_blank" rel="noopener">nhắn Zalo</a>.</p>';
  });

  var y = document.getElementById('year'); if (y) y.textContent = new Date().getFullYear();
})();
