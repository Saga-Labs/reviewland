"""Japanese editions of the shared-document and Wispr Flow guides."""
from .dec07_dictation_documents import PAGES as documents
from .dec07_wispr_no_subscription import PAGES as alternatives


def japanese(original, title, desc, kicker, body):
    return {
        **original, "lang": "ja", "path": "ja/" + original["path"], "title": title, "h1": title,
        "description": desc, "llms": desc, "kicker": kicker,
        "body_html": f'<article><div class="hero"><p class="kicker">{kicker}</p><h1>{title}</h1>'
                     f'<p class="meta">Reviewland · <time datetime="2026-12-07">2026年12月7日</time> · '
                     f'<a href="/{original["path"]}" lang="en">English</a></p></div>{body}</article>',
    }


PAGES = [
    japanese(documents[0], "Google ドキュメントとWordの音声入力を比較。共同編集しやすいのはどれ？",
             "パソコンとiPhoneでの音声入力の始め方と、日本語で使える操作を解説。段落、見出し、コメントまで含めて、共有できる原稿になるかを試します。", "文書作成",
             """<div class="answer"><p>チームがGoogle ドキュメントで原稿を直すなら、その文書の「音声入力」から始めましょう。Wordファイルをやり取りしているなら、Microsoft 365の「ディクテーション」が便利です。外出先でiPhoneから一段落だけ書き足す場合は、開いている文書でキーボードのマイクをタップすれば入力できます。</p></div>
<h2>文書に合わせて入力方法を選ぶ</h2>
<table><thead><tr><th>ツール</th><th>始め方</th><th>注意したいこと</th></tr></thead><tbody>
<tr><td>Google ドキュメント</td><td>パソコンのChrome、Edge、Safariの対応バージョンで「ツール」→「音声入力」。マイクを許可して日本語を選びます。</td><td>日本語の文章を入力できます。Googleが案内する編集用の音声コマンドは英語のみなので、日本語の見出しや書式は画面から設定します。</td></tr>
<tr><td>Microsoft Word</td><td>対応版のWordでMicrosoft 365にサインインし、「ホーム」→「ディクテーション」を選びます。</td><td>マイクと安定したインターネット接続を用意し、認識言語を確認します。</td></tr>
<tr><td>Appleの音声入力</td><td>編集したい段落にカーソルを置き、iPhoneのキーボードのマイクか、Macで設定した音声入力ショートカットを使います。</td><td>見出しのスタイル、コメント、変更履歴は文書側の機能で操作します。</td></tr></tbody></table>
<p><a href="https://support.google.com/docs/answer/4492226?hl=ja">Googleの対応ブラウザと言語</a> · <a href="https://support.microsoft.com/ja-jp/word/dictate-your-documents-in-word-for-the-web">Wordの音声入力</a> · <a href="https://support.apple.com/ja-jp/guide/iphone/iph2c0651d2/ios">iPhoneの音声入力</a></p>
<h2>三段落の依頼文で、編集のしやすさを確かめる</h2>
<p>空の文書に、次の三文を一段落ずつ吹き込んでください。</p><blockquote><p>リハーサル用に椅子を12脚用意してください。</p><p>通訳の方の分を、あと2脚確保してください。</p><p>正午までに、佐藤さんに合計を伝えてください。</p></blockquote>
<p>最初の「12脚」を「20脚」に直し、文頭に「会場準備」という見出しを追加します。最後に「佐藤さん」を選び、どの部署の方かコメントで質問してください。相手が元の文書上でその質問に返信できれば、音声入力から共同編集まで一通り試せています。</p>
<h2>別のキーボードを試すなら</h2>
<p>iPhoneでDocs、Word、メールを行き来する方は、普段使うそれぞれの入力欄で同じ文を試しましょう。Reviewlandの運営元Saga Labsも端末内で音声認識するキーボードを提供しています。事前にモデルをダウンロードし、誤変換の修正とコメントまで含めた所要時間を比べてください。<a href="https://apps.apple.com/jp/app/id6834709098?pt=118348020&amp;ct=reviewland-speakboard&amp;mt=8">App Storeで見る</a> · <a href="https://aisagalab.com/speakboard/ja/demo/?utm_source=reviewland">iPhoneの音声入力を10秒の動画で見る</a></p>"""),
    japanese(alternatives[0], "Wispr Flowの代替アプリ3選｜iPhoneとMacでサブスクなしの音声入力",
             "Appleの標準音声入力、Spokenlyの無料ローカルモデル、Superwhisperの買い切りプランを比較。人名と言い直しを含む例文で、自分に合う選択肢を試せます。", "購入ガイド",
             """<div class="answer"><p>短い返信ならAppleの標準音声入力、無料でローカルモデルを使いたいならSpokenly、文章の整形ルールを作って長く使いたいならSuperwhisperの買い切りプランが候補です。今の利用量がWispr Flowの無料枠に収まる方は、設定を変えずに使い続ける方法もあります。</p></div>
<table><thead><tr><th>候補</th><th>費用の考え方</th><th>決める前に試すこと</th></tr></thead><tbody>
<tr><td>Appleの音声入力</td><td>iPhoneとMacに標準搭載</td><td>普段の返信でどれだけ手直しが必要か</td></tr>
<tr><td>Spokenly</td><td>無料プランでローカルモデルを選択</td><td>日本語に対応するモデルが自分の端末で快適に動くか</td></tr>
<tr><td>Superwhisper</td><td>Proに買い切りの選択肢あり</td><td>自分で作る文章整形ルールに購入額に見合う価値があるか</td></tr></tbody></table>
<h2>短いメッセージならAppleの標準音声入力</h2>
<p>iPhoneでは返信欄を開いてキーボードのマイクをタップ。Macでは「システム設定」→「キーボード」→「音声入力」でショートカットを確認します。いつもの返信を一件、取引先の名前を含む文を一件試してみましょう。目的が移動中の文字入力を減らすことなら、追加費用なしで判断できます。<a href="https://support.apple.com/ja-jp/guide/iphone/iph2c0651d2/ios">iPhoneの手順</a> · <a href="https://support.apple.com/ja-jp/guide/mac-help/mh40584/mac">Macの手順</a></p>
<h2>Spokenlyで無料のローカルモデルを使う</h2>
<p>Spokenlyの料金表では、無料プランでWhisperなどのローカルモデルを回数制限なく使えます。日本語に対応するモデルを選び、まずiPhoneにダウンロードしましょう。Macで快適なサイズのモデルでも、iPhoneでは入力後の待ち時間が気になるかもしれません。外部サービスの有料APIキーを接続すると、その提供元の料金がかかる場合があります。<a href="https://spokenly.app/pricing">Spokenlyの料金表</a> · <a href="https://spokenly.app/iphone">iPhoneの動作条件</a></p>
<h2>言い直しの整理まで任せたいならSuperwhisper</h2>
<p>話したままの文章を、読みやすいメールに整えてほしい方は、購入前に整形の仕上がりを確認しましょう。Superwhisperは書式の指示をカスタマイズでき、買い切りプランも選べます。公式FAQによると、Proライセンスは自分の複数の端末で利用できます。<a href="https://superwhisper.com/">Superwhisperの料金とFAQ</a></p>
<h2>乗り換える前に、同じ例文を二台で試す</h2>
<p>「デモは木曜、いえ、金曜の10時に変更してください。招待には齋藤さんも入れてください」と吹き込んでみてください。最終的な曜日は金曜になりましたか。「さいとう」には複数の漢字表記があり、音声だけでは正解を決められません。普段使う表記に直す手間も含めて、Flowと候補のアプリをiPhone、Macの両方で比べましょう。</p>
<p>Wispr Flow自体にも週ごとの無料枠があります。乗り換える前に現在の利用量を確認してください。Reviewlandの運営元Saga Labsもサブスクリプション型の音声入力キーボードを提供しています。今回は継続課金なしで使える選択肢を比較しました。<a href="https://wisprflow.ai/pricing">Wispr Flowの公式料金表</a></p>"""),
]
