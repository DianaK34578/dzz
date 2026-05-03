from django.http import HttpResponse

def index(request):
    return HttpResponse("""
<!DOCTYPE html>
<html lang="uk">
<head>
    <meta charset="UTF-8">
    <title>Мій Блог</title>

    <style>
        body {
            font-family: Arial;
            margin: 0;
            background: #f4f4f4;
        }

        header {
            background: #2c3e50;
            color: white;
            text-align: center;
            padding: 20px;
        }

        nav a {
            color: white;
            margin: 0 10px;
            text-decoration: none;
        }

        .hero {
            background: #3498db;
            color: white;
            text-align: center;
            padding: 60px;
        }

        /* ⭐ Блок "про мене" по центру */
        .about {
            display: flex;
            flex-direction: column;
            align-items: center;
            text-align: center;
            padding: 20px;
            max-width: 800px;
            margin: 0 auto;
        }

        .posts {
            padding: 20px;
        }

        .post {
            background: white;
            margin: 10px auto;
            padding: 15px;
            max-width: 700px;
            border-radius: 10px;
            box-shadow: 0 2px 6px rgba(0,0,0,0.1);
        }

        footer {
            background: #2c3e50;
            color: white;
            text-align: center;
            padding: 15px;
        }
    </style>

</head>
<body>

<header>
    <h1>Мій Блог</h1>
    <nav>
        <a href="#">Головна</a>
        <a href="#">Про мене</a>
        <a href="#">Фотографії</a>
    </nav>
</header>

<div class="about">
    <h2>Коротко про мене</h2>
    <p>
        Я вчуся в 9 класі в Литві. Розмовляю чотирма мовами: литовською, українською, російською та англійською. 
        Також вивчаю іспанську та французьку. Обожнюю хімію та математику. 
        Займаюся спортом вже 10 років і зараз знаходжуся в збірній Литви зі спортивної аеробіки.
    </p>
</div>

<section class="posts">
    <h2>Доповнення</h2>

    <div class="post">
        <h3>Мої досягнення</h3>
        <p>Досягнення зі спорту та школи.</p>
    </div>

    <div class="post">
        <h3>Подорожі</h3>
        <p>Де я була.</p>
    </div>

</section>

<footer>
    2026 Мій Блог
</footer>

</body>
</html>
""")