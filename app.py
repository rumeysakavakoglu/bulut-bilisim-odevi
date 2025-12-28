from flask import Flask, render_template_string
from datetime import datetime
import socket

app = Flask(__name__)

@app.route('/')
def home():
    # 'r' harfi (raw string) kullanarak Windows dosya yollarındaki ters eğik çizgi hatalarını önledik.
    html_content = r"""
<!DOCTYPE html>
<html lang="tr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Bulut Bilisim Portfolyosu</title>
    <link href="https://fonts.googleapis.com/css2?family=Roboto:wght@300;400;700&display=swap" rel="stylesheet">
    <style>
        /* Temel Ayarlar */
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body, html { height: 100%; font-family: 'Roboto', sans-serif; scroll-behavior: smooth; overflow-x: hidden; }

        /* Arka Plan Görseli (Sakarya Üniversitesi Kampüs Görseli) */
        .bg-overlay {
            position: fixed;
            top: 0; left: 0; width: 100%; height: 100%;
            background: url('https://lh3.googleusercontent.com/d/1g_TTudxrlsQnK2S1OjV22QypwPqM5Qqo') no-repeat center center fixed;
            background-size: cover;
            filter: blur(10px) brightness(0.5);
            z-index: -1;
            transform: scale(1.1);
        }

        /* Navigasyon Çubuğu */
        nav {
            background: rgba(0, 31, 63, 0.9);
            position: sticky;
            top: 0;
            display: flex;
            justify-content: center;
            padding: 15px 0;
            z-index: 1000;
            box-shadow: 0 4px 15px rgba(0,0,0,0.3);
        }

        .nav-btn {
            background: none;
            border: none;
            color: white;
            padding: 10px 20px;
            margin: 0 10px;
            cursor: pointer;
            font-size: 0.9rem;
            font-weight: bold;
            text-transform: uppercase;
            transition: 0.3s;
            border-bottom: 2px solid transparent;
        }

        .nav-btn:hover, .nav-btn.active {
            color: #00d2ff;
            border-bottom: 2px solid #00d2ff;
        }

        /* İçerik Konteynırı */
        .container {
            max-width: 1000px;
            margin: 50px auto;
            padding: 20px;
            min-height: 70vh;
        }

        .tab-content {
            display: none;
            background: rgba(255, 255, 255, 0.95);
            color: #333;
            padding: 40px;
            border-radius: 15px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.5);
            animation: fadeIn 0.5s ease;
        }

        .tab-content.active { display: block; }

        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(20px); }
            to { opacity: 1; transform: translateY(0); }
        }

        h2 { color: #001f3f; margin-bottom: 20px; border-bottom: 2px solid #eee; padding-bottom: 10px; }
        
        .info-section {
            display: flex;
            gap: 20px;
            align-items: center;
            flex-wrap: wrap;
        }

        .info-text { flex: 1; min-width: 300px; line-height: 1.7; }
        
        .info-img {
            flex: 1;
            min-width: 300px;
            height: 250px;
            border-radius: 10px;
            object-fit: cover;
            border: 5px solid #001f3f;
        }

        .pdf-container {
             width: 100%;
             height: 850px; 
             border-radius: 8px;
             overflow: hidden;
             border: 2px solid #001f3f; 
             background: #525659; 
        }

        footer {
            text-align: center;
            padding: 30px;
            color: white;
            background: rgba(0, 31, 63, 0.8);
            margin-top: 50px;
        }

        @media (max-width: 768px) {
            nav { flex-direction: column; align-items: center; }
            .nav-btn { margin: 5px 0; }
        }
    </style>
</head>
<body>

    <div class="bg-overlay"></div>

    <nav>
        <button class="nav-btn active" onclick="openTab(event, 'nedir')">BULUT BİLİŞİM NEDİR</button>
        <button class="nav-btn" onclick="openTab(event, 'ornekler')">NE İÇİN KULLANILIR / ÖRNEKLER</button>
        <button class="nav-btn" onclick="openTab(event, 'araclar')">BULUT BİLİŞİM ARAÇLARI</button>
        <button class="nav-btn" onclick="openTab(event, 'rapor')">DETAYLI RAPORUM</button>
    </nav>

    <div class="container">
        <div id="nedir" class="tab-content active">
            <h2>BULUT BİLİŞİM NEDİR?</h2>
            <div class="info-section">
                <div class="info-text">
                    <p>National Institute of Standards and Technology (NIST) tarafından bulut bilişim şu şekilde tanımlanmıştır: 
                    "Talep üzerine, yapılandırılabilir bilgi işlem kaynaklarının (örneğin ağlar, sunucular, depolama, uygulamalar ve hizmetler) 
                    minimum yönetim çabası veya hizmet sağlayıcı etkileşimi ile hızlı bir şekilde sağlanmasını ve serbest bırakılmasını sağlayan bir modeldir."</p>
                    <p>Gridler ve kümeler (cluster) bulut bilişimin temelleridir. Bulut bilişimin doğuşu, işletmelerin ihtiyaçları ve endüstri liderlerinin motivasyonlarıyla şekillenmiştir.</p>
                </div>
                <img src="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRkmpL0m3eiFsKYb45kabBjiuUtJqdnd2GZCg&s" alt="Cloud" class="info-img">
            </div>
        </div>

        <div id="ornekler" class="tab-content">
            <h2>KULLANIM ALANLARI VE ÖRNEKLER</h2>
            <div class="info-section">
                <img src="https://dralabay.wordpress.com/wp-content/uploads/2014/01/bulut_bilisim.png" alt="Tech" class="info-img">
                <div class="info-text">
                    <p>Maliyet Azaltma İhtiyacı, Altyapı İşletme Yükleri, İşletme Çevikliği gibi ihtiyaçlardan ortaya çıkan bulut bilişimin sunduğu bazı çözümler şunlardır:</p>
                    <ul>
                        <li><strong>Veri Depolama:</strong> Google Drive, iCloud, Dropbox.</li>
                        <li><strong>Yayıncılık:</strong> Netflix ve Spotify tüm içeriklerini bulutta tutar.</li>
                        <li><strong>Geliştirme:</strong> Web sitelerinin dünya genelinde hızlı açılmasını sağlar.</li>
                    </ul>
                </div>
            </div>
        </div>

        <div id="araclar" class="tab-content">
            <h2>BULUT BİLİŞİM ARAÇLARI</h2>
            <div class="info-section">
                <div class="info-text">
                    <p>Sektörde en çok tercih edilen üç dev platform şunlardır:</p>
                    <br>
                    <p>1. <strong>Google Cloud (GCP):</strong> Yapay zeka ve veri analitiğinde çok güçlüdür.</p>
                    <p>2. <strong>Amazon Web Services (AWS):</strong> En geniş hizmet yelpazesine sahip liderdir.</p>
                    <p>3. <strong>Microsoft Azure:</strong> Kurumsal şirketler için en uyumlu çözümdür.</p>
                </div>
                <img src="https://thro.com.tr/wp-content/uploads/2025/02/En-Iyi-Ucretsiz-Bulut-Depolama-Hizmetleri-1-scaled.webp" alt="Tools" class="info-img">
            </div>
        </div>

        <div id="rapor" class="tab-content">
            <h2>Detaylı Proje Raporu</h2>
            <div class="pdf-container">
                <embed src="https://drive.google.com/file/d/1VEGS_tKW8Attl9YzIDm-_uOKnYOapxqM/preview" type="application/pdf" width="100%" height="100%" />
            </div>
        </div>
    </div>

    <footer>
        <p>Hazırlayan: <strong>Rumeysa KAVAKOĞLU </strong> | 2025 Bulut Bilişim Dersi Ödevi</p>
    </footer>

    <script>
        function openTab(evt, tabName) {
            var i, tabContent, navBtns;
            tabContent = document.getElementsByClassName("tab-content");
            for (i = 0; i < tabContent.length; i++) {
                tabContent[i].classList.remove("active");
            }
            navBtns = document.getElementsByClassName("nav-btn");
            for (i = 0; i < navBtns.length; i++) {
                navBtns[i].classList.remove("active");
            }
            document.getElementById(tabName).classList.add("active");
            evt.currentTarget.classList.add("active");
        }
    </script>
</body>
</html>
"""
    return render_template_string(html_content)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
