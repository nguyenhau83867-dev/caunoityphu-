# -*- coding: utf-8 -*-
# Trang web cau noi hay cua cac ty phu - chay tren Pydroid 3 (ban rut gon, it thut le)
import os, json, threading, webbrowser, http.server, socketserver

# (tac gia, vai tro, linh vuc, nguyen van, ban dich, bi quyet, tu khoa)
DATA = [
("Warren Buffett","Chủ tịch Berkshire Hathaway","Đầu tư","Price is what you pay. Value is what you get.","Giá là thứ bạn bỏ ra. Giá trị là thứ bạn nhận được.","Đừng mua vì rẻ, hãy mua vì giá trị thật: tìm doanh nghiệp tốt ở mức giá hợp lý.","chứng khoán cổ phiếu giá trị"),
("Warren Buffett","Chủ tịch Berkshire Hathaway","Đầu tư","Be fearful when others are greedy, and greedy when others are fearful.","Hãy sợ hãi khi người khác tham lam, và tham lam khi người khác sợ hãi.","Đi ngược đám đông có kỷ luật: giữ sẵn tiền mặt để mua khi thị trường hoảng loạn.","chứng khoán tâm lý thị trường"),
("Warren Buffett","Chủ tịch Berkshire Hathaway","Đầu tư","Risk comes from not knowing what you're doing.","Rủi ro đến từ việc bạn không biết mình đang làm gì.","Chỉ đầu tư vào thứ mình hiểu rõ.","rủi ro hiểu biết"),
("Warren Buffett","Chủ tịch Berkshire Hathaway","Tư duy & Học tập","The best investment you can make is an investment in yourself.","Khoản đầu tư tốt nhất bạn có thể làm là đầu tư vào chính mình.","Kiến thức và kỹ năng không ai lấy đi được và sinh lời cả đời.","phát triển bản thân kỹ năng"),
("Warren Buffett","Chủ tịch Berkshire Hathaway","Thương hiệu & Uy tín","It takes 20 years to build a reputation and five minutes to ruin it.","Phải mất 20 năm để xây dựng danh tiếng và chỉ 5 phút để phá hủy nó.","Uy tín là tài sản quý nhất: luôn làm điều đúng, kể cả khi không ai nhìn.","danh tiếng niềm tin đạo đức"),
("Charlie Munger","Phó chủ tịch Berkshire Hathaway","Tư duy & Học tập","Invert, always invert.","Hãy đảo ngược vấn đề, luôn luôn đảo ngược.","Thay vì hỏi làm sao thành công, hãy hỏi điều gì sẽ khiến mình thất bại rồi tránh nó.","tư duy giải quyết vấn đề"),
("Charlie Munger","Phó chủ tịch Berkshire Hathaway","Đầu tư","The big money is not in the buying and selling, but in the waiting.","Tiền lớn không nằm ở việc mua bán, mà ở việc chờ đợi.","Kiên nhẫn nắm giữ tài sản tốt dài hạn để hưởng lãi kép.","dài hạn kiên nhẫn lãi kép"),
("Charlie Munger","Phó chủ tịch Berkshire Hathaway","Tư duy & Học tập","Spend each day trying to be a little wiser than you were when you woke up.","Mỗi ngày hãy cố gắng khôn ngoan hơn một chút so với lúc thức dậy.","Học đều đặn mỗi ngày: đọc nhiều, nghĩ sâu, tiến bộ nhỏ nhưng liên tục.","đọc sách thói quen"),
("Bill Gates","Đồng sáng lập Microsoft","Lãnh đạo & Chiến lược","Success is a lousy teacher. It seduces smart people into thinking they can't lose.","Thành công là người thầy tồi. Nó khiến người thông minh tưởng rằng mình không thể thua.","Luôn tự phê bình, nhất là khi đang thắng.","khiêm tốn thành công"),
("Bill Gates","Đồng sáng lập Microsoft","Bán lẻ & Khách hàng","Your most unhappy customers are your greatest source of learning.","Khách hàng không hài lòng nhất chính là nguồn học hỏi lớn nhất của bạn.","Lắng nghe phàn nàn và biến nó thành cải tiến sản phẩm.","khách hàng phản hồi dịch vụ"),
("Steve Jobs","Đồng sáng lập Apple","Công nghệ","The only way to do great work is to love what you do.","Cách duy nhất để làm nên việc lớn là yêu việc mình làm.","Chọn lĩnh vực mình đủ đam mê để bền bỉ qua những giai đoạn khó.","đam mê sự nghiệp"),
("Steve Jobs","Đồng sáng lập Apple","Sáng tạo & Đổi mới","Stay hungry, stay foolish.","Hãy luôn khao khát, hãy luôn dại khờ.","Giữ tâm thế người mới học, dám thử những điều chưa ai làm.","học hỏi dám thử"),
("Jeff Bezos","Người sáng lập Amazon","Sáng tạo & Đổi mới","If you double the number of experiments you do per year, you're going to double your inventiveness.","Nếu bạn nhân đôi số thí nghiệm mỗi năm, bạn sẽ nhân đôi khả năng sáng tạo của mình.","Thử nghiệm nhiều, nhỏ và nhanh; chấp nhận phần lớn thử nghiệm không thành công.","thử nghiệm sai lầm"),
("Jeff Bezos","Người sáng lập Amazon","Lãnh đạo & Chiến lược","We are stubborn on vision. We are flexible on details.","Chúng tôi kiên định với tầm nhìn nhưng linh hoạt với chi tiết.","Giữ mục tiêu dài hạn cố định, còn cách thực hiện thì sẵn sàng thay đổi.","tầm nhìn chiến lược"),
("Jeff Bezos","Người sáng lập Amazon","Khởi nghiệp","I knew that if I failed I wouldn't regret that, but I knew the one thing I might regret is not ever having tried.","Tôi biết nếu thất bại mình sẽ không hối tiếc, nhưng điều có thể khiến tôi hối tiếc là chưa từng thử.","Khi phân vân, hãy hình dung mình ở tuổi 80: bạn sẽ tiếc vì không dám làm điều gì?","quyết định dám thử bắt đầu"),
("Jeff Bezos","Người sáng lập Amazon","Thương hiệu & Uy tín","Your brand is what other people say about you when you're not in the room.","Thương hiệu là điều người khác nói về bạn khi bạn không có mặt.","Xây thương hiệu bằng hành động nhất quán chứ không phải bằng lời quảng cáo.","danh tiếng marketing"),
("Elon Musk","CEO Tesla & SpaceX","Công nghệ","When something is important enough, you do it even if the odds are not in your favor.","Khi một điều đủ quan trọng, bạn vẫn làm nó dù cơ hội không nghiêng về phía mình.","Chọn bài toán thật sự quan trọng, rồi kiên trì giải kể cả khi xác suất thấp.","mục tiêu lớn kiên trì"),
("Elon Musk","CEO Tesla & SpaceX","Sáng tạo & Đổi mới","Failure is an option here. If things are not failing, you are not innovating enough.","Thất bại là một lựa chọn ở đây. Nếu mọi thứ không thất bại, nghĩa là bạn chưa đổi mới đủ.","Coi thất bại là dữ liệu, thử nhanh, sai sớm, sửa sớm.","đổi mới thất bại thử nghiệm"),
("Mark Zuckerberg","Người sáng lập Facebook (Meta)","Khởi nghiệp","The biggest risk is not taking any risk.","Rủi ro lớn nhất là không dám chấp nhận bất kỳ rủi ro nào.","Trong thế giới thay đổi nhanh, đứng yên mới là chiến lược nguy hiểm nhất.","rủi ro thay đổi"),
("Jack Ma","Đồng sáng lập Alibaba","Thất bại & Kiên trì","Never give up. Today is hard, tomorrow will be worse, but the day after tomorrow will be sunshine.","Đừng bao giờ bỏ cuộc. Hôm nay khó khăn, ngày mai còn khó hơn, nhưng ngày kia sẽ có nắng.","Kiên trì vượt qua giai đoạn khó nhất, đó là lúc nhiều người bỏ cuộc.","bỏ cuộc vượt khó"),
("Oprah Winfrey","Nhà truyền thông, tỷ phú tự thân","Thất bại & Kiên trì","Turn your wounds into wisdom.","Hãy biến vết thương của bạn thành trí tuệ.","Rút bài học từ mọi tổn thương và biến chúng thành sức mạnh.","vượt khó trưởng thành"),
("Sam Walton","Người sáng lập Walmart","Bán lẻ & Khách hàng","There is only one boss. The customer.","Chỉ có một ông chủ: khách hàng.","Đặt khách hàng làm trung tâm: giá tốt, dịch vụ tốt, họ sẽ quay lại.","bán hàng cửa hàng dịch vụ"),
("Henry Ford","Người sáng lập Ford Motor","Lãnh đạo & Chiến lược","Whether you think you can, or you think you can't, you're right.","Dù bạn nghĩ mình làm được hay không làm được, bạn đều đúng.","Niềm tin vào bản thân quyết định hành động và kết quả.","niềm tin tự tin tư duy"),
("Andrew Carnegie","Ông trùm ngành thép","Đầu tư","Put all your eggs in one basket and then watch that basket.","Hãy bỏ tất cả trứng vào một giỏ rồi canh giỏ đó thật kỹ.","Tập trung vào ít thứ nhưng theo dõi sát (khác với quan điểm đa dạng hóa).","tập trung rủi ro"),
("Ray Dalio","Người sáng lập Bridgewater","Tư duy & Học tập","Pain + Reflection = Progress.","Đau đớn + Suy ngẫm = Tiến bộ.","Sau mỗi sai lầm hãy viết ra bài học để không lặp lại.","phản tư sai lầm nhật ký"),
("Richard Branson","Người sáng lập Virgin Group","Khởi nghiệp","Business opportunities are like buses, there's always another one coming.","Cơ hội kinh doanh giống như xe buýt, luôn có chuyến khác sắp đến.","Đừng tiếc một cơ hội đã qua, hãy chuẩn bị tốt để đón cơ hội kế tiếp.","cơ hội kinh doanh"),
("Mark Cuban","Doanh nhân, nhà đầu tư","Thất bại & Kiên trì","It doesn't matter how many times you fail. You only have to be right once.","Bạn thất bại bao nhiêu lần không quan trọng. Bạn chỉ cần đúng một lần.","Thất bại rẻ và nhỏ, thành công đủ lớn để bù tất cả.","thất bại kiên trì"),
("Sara Blakely","Người sáng lập Spanx","Khởi nghiệp","Don't be intimidated by what you don't know. That can be your greatest strength.","Đừng sợ những điều mình chưa biết. Đó có thể là sức mạnh lớn nhất của bạn.","Góc nhìn của người ngoài ngành giúp bạn tìm ra cách làm mới.","ý tưởng sáng tạo người mới"),
("Peter Thiel","Đồng sáng lập PayPal","Lãnh đạo & Chiến lược","Competition is for losers.","Cạnh tranh là dành cho kẻ thua cuộc.","Tạo ra thị trường ngách riêng thay vì đối đầu trực diện với đối thủ.","độc quyền khác biệt cạnh tranh"),
("Larry Page","Đồng sáng lập Google","Công nghệ","If you're changing the world, you're working on important things.","Nếu bạn đang thay đổi thế giới, bạn đang làm những việc quan trọng.","Nhắm tới vấn đề lớn, đôi khi khó hơn nhưng ít người cạnh tranh.","mục tiêu lớn đổi mới"),
]

TIPS = {
"Đầu tư": ["Chỉ đầu tư vào thứ mình hiểu rõ.", "Nhìn dài hạn, kiên nhẫn chờ lãi kép.", "Giữ bình tĩnh và có tiền mặt khi thị trường hoảng loạn."],
"Khởi nghiệp": ["Dám bắt đầu và chấp nhận rủi ro có tính toán.", "Bám sát vấn đề thật của khách hàng.", "Cơ hội luôn có thêm, quan trọng là chuẩn bị sẵn."],
"Công nghệ": ["Làm việc mình yêu thích để bền bỉ.", "Chọn bài toán lớn, quan trọng.", "Học liên tục và thử nghiệm nhanh."],
"Lãnh đạo & Chiến lược": ["Tầm nhìn kiên định, chi tiết linh hoạt.", "Khiêm tốn học hỏi kể cả khi thành công.", "Tạo sự khác biệt thay vì cạnh tranh trực diện."],
"Bán lẻ & Khách hàng": ["Khách hàng là trung tâm của mọi quyết định.", "Biến phàn nàn thành cơ hội cải tiến.", "Dịch vụ tốt tạo khách hàng quay lại."],
"Tư duy & Học tập": ["Đảo ngược vấn đề: tránh thất bại trước.", "Ghi lại bài học sau mỗi sai lầm.", "Mỗi ngày tiến bộ một chút."],
"Thất bại & Kiên trì": ["Coi thất bại là bài học, không phải dấu chấm hết.", "Chỉ cần đúng một lần đủ lớn.", "Không bỏ cuộc ở giai đoạn khó nhất."],
"Thương hiệu & Uy tín": ["Uy tín xây rất lâu, mất rất nhanh.", "Hành động nhất quán tạo nên thương hiệu.", "Đạo đức là nền tảng dài hạn."],
"Sáng tạo & Đổi mới": ["Thử nghiệm nhiều, nhỏ và nhanh.", "Giữ tâm thế người mới học.", "Chấp nhận phần lớn thử nghiệm sẽ không thành công."],
}

HTML = r"""<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Câu nói hay của các tỷ phú</title>
<style>
*{box-sizing:border-box}
body{margin:0;font-family:Arial,sans-serif;background:#0f1b2d;color:#eef2f7;line-height:1.5}
.w{max-width:860px;margin:0 auto;padding:16px}
h1{font-size:24px;margin:8px 0 4px;color:#ffd166}
.sub{color:#9fb3c8;margin:0 0 14px;font-size:14px}
#q{display:block;width:100%;padding:14px 16px;font-size:17px;border-radius:12px;border:2px solid #2d4263;background:#16263f;color:#fff;outline:none}
.chip{display:inline-block;margin:4px 4px 0 0;padding:7px 12px;border-radius:20px;border:1px solid #2d4263;background:#16263f;color:#cfe0f3;font-size:13px;cursor:pointer}
.on{background:#ffd166;color:#1b1b1b;font-weight:bold}
.btn{margin-top:10px;padding:8px 14px;border-radius:10px;border:0;background:#e63946;color:#fff;font-size:14px}
.cnt{color:#9fb3c8;font-size:14px;margin:12px 0}
.tips{background:#1d3557;border-left:5px solid #ffd166;border-radius:10px;padding:12px 14px;margin:10px 0}
.tips h3{margin:0 0 6px;font-size:16px;color:#ffd166}
.tips ul{margin:0;padding-left:20px}
.card{background:#16263f;border-radius:14px;padding:16px;margin:12px 0;border:1px solid #243b5e}
.qt{font-size:19px;font-weight:bold}
.en{font-size:14px;color:#9fb3c8;font-style:italic;margin:4px 0 10px}
.tag{margin-left:6px;padding:2px 9px;border-radius:12px;background:#243b5e;color:#ffd166;font-size:12px}
.sec{margin-top:10px;padding:10px 12px;border-radius:10px;background:#0f1b2d;border:1px dashed #3a5a8a;font-size:14px}
.cp{margin-top:10px;padding:5px 12px;border-radius:8px;border:1px solid #3a5a8a;background:transparent;color:#9fb3c8;font-size:12px}
.ft{color:#6c819b;font-size:12px;text-align:center;margin:24px 0 8px}
</style></head><body><div class="w">
<h1>💰 Câu nói hay của các tỷ phú</h1>
<p class="sub">Tìm theo lĩnh vực, chủ đề hoặc tên người. Ví dụ: đầu tư, khởi nghiệp, khách hàng, Buffett...</p>
<input id="q" type="text" placeholder="🔍 Nhập chủ đề, lĩnh vực hoặc tên người..." autocomplete="off">
<div id="chips"></div>
<button class="btn" id="rnd">🎲 Câu ngẫu nhiên</button>
<div class="cnt" id="cnt"></div><div id="tips"></div><div id="list"></div>
<div class="ft">Bản dịch tiếng Việt chỉ mang tính tham khảo. Hãy kiểm chứng nguồn nếu dùng chính thức.</div>
</div>
<script>
var ROWS=__DATA__, TIPS=__TIPS__, Q=[], FIELDS=[], active="";
function $(id){return document.getElementById(id);}
function norm(s){s=(s||"").toLowerCase();if(s.normalize){s=s.normalize("NFD").replace(/[\u0300-\u036f]/g,"");}return s.replace(/đ/g,"d");}
function esc(s){return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;");}
for(var i=0;i<ROWS.length;i++){var r=ROWS[i];var o={a:r[0],r:r[1],f:r[2],en:r[3],vi:r[4],s:r[5]};o._s=norm(r.join(" "));Q.push(o);if(FIELDS.indexOf(o.f)<0){FIELDS.push(o.f);}}
function toks(){var q=norm($("q").value).replace(/^\s+|\s+$/g,"");return q?q.split(/\s+/):[];}
function hasAll(t,tk){for(var b=0;b<tk.length;b++){if(t.indexOf(tk[b])<0){return false;}}return true;}
function draw(list){
var h="";
if(!list.length){h='<div class="card">Không tìm thấy. Thử: đầu tư, khởi nghiệp, công nghệ, khách hàng, kiên trì...</div>';}
for(var a=0;a<list.length;a++){var it=list[a];
h+='<div class="card"><div class="qt">“'+esc(it.vi)+'”</div><div class="en">"'+esc(it.en)+'"</div><div><b>'+esc(it.a)+'</b> — '+esc(it.r)+'<span class="tag">'+esc(it.f)+'</span></div><div class="sec"><b>💡 Bí quyết:</b> '+esc(it.s)+'</div><button class="cp" data-i="'+Q.indexOf(it)+'">📋 Sao chép</button></div>';}
$("list").innerHTML=h;}
function render(){
var tk=toks(),list=[],tips=[],t="",a,b;
for(a=0;a<Q.length;a++){if(active&&Q[a].f!==active){continue;}if(hasAll(Q[a]._s,tk)){list.push(Q[a]);}}
if(active){tips=[active];}else if(tk.length){for(var f in TIPS){if(hasAll(norm(f),tk)){tips.push(f);}}}
for(a=0;a<tips.length&&a<2;a++){t+='<div class="tips"><h3>🔑 Bí quyết chung — '+esc(tips[a])+'</h3><ul>';for(b=0;b<TIPS[tips[a]].length;b++){t+="<li>"+esc(TIPS[tips[a]][b])+"</li>";}t+="</ul></div>";}
$("tips").innerHTML=t;
$("cnt").innerHTML="Tìm thấy <b>"+list.length+"</b> câu nói";
draw(list);}
function chips(){
var h='<span class="chip'+(active?"":" on")+'" data-f="">Tất cả</span>';
for(var a=0;a<FIELDS.length;a++){h+='<span class="chip'+(active===FIELDS[a]?" on":"")+'" data-f="'+esc(FIELDS[a])+'">'+esc(FIELDS[a])+"</span>";}
$("chips").innerHTML=h;}
function cp(txt){
if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(txt);return;}
var ta=document.createElement("textarea");ta.value=txt;document.body.appendChild(ta);ta.select();
try{document.execCommand("copy");}catch(e){}
document.body.removeChild(ta);}
$("chips").onclick=function(e){var t=e.target||e.srcElement;if(t.getAttribute&&t.getAttribute("data-f")!==null){active=t.getAttribute("data-f");chips();render();}};
$("list").onclick=function(e){var t=e.target||e.srcElement;if(t.getAttribute&&t.getAttribute("data-i")!==null){var it=Q[parseInt(t.getAttribute("data-i"),10)];cp('"'+it.vi+'" - '+it.a);t.innerHTML="✅ Đã sao chép";}};
$("rnd").onclick=function(){$("cnt").innerHTML="Câu nói ngẫu nhiên";$("tips").innerHTML="";draw([Q[Math.floor(Math.random()*Q.length)]]);};
$("q").oninput=render;$("q").onkeyup=render;
chips();render();
</script></body></html>
"""

html = HTML.replace("__DATA__", json.dumps(DATA, ensure_ascii=False).replace("</", "<\\/"))
html = html.replace("__TIPS__", json.dumps(TIPS, ensure_ascii=False).replace("</", "<\\/"))

name = "caunoi_ty_phu.html"
folder = None
for d in (os.getcwd(), "/storage/emulated/0/Download", "/sdcard/Download"):
    try:
        f = open(os.path.join(d, name), "w", encoding="utf-8")
        f.write(html)
        f.close()
        print("Da tao file:", os.path.join(d, name))
        if folder is None:
            folder = d
    except Exception as e:
        print("Khong ghi duoc vao", d, e)

if folder is None:
    print("Khong luu duoc file. Hay cap quyen bo nho cho Pydroid 3.")
else:
    os.chdir(folder)
    socketserver.TCPServer.allow_reuse_address = True
    httpd = None
    for port in range(8000, 8020):
        try:
            httpd = socketserver.TCPServer(("127.0.0.1", port), http.server.SimpleHTTPRequestHandler)
            break
        except OSError:
            pass
    if httpd is None:
        print("Khong mo duoc may chu. Hay mo file HTML trong Download bang Chrome.")
    else:
        url = "http://127.0.0.1:%d/%s" % (port, name)
        print("Mo trang web:", url)
        print("Neu Chrome khong tu mo, hay mo Chrome va go dia chi tren.")
        print("Dung bam dung chuong trinh khi dang xem trang.")
        threading.Timer(1.0, webbrowser.open, [url]).start()
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            pass
