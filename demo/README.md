# NeuroState UI デモ

検索バーに文字を打つと、NeuroState（神経伝達物質モデル）が更新されUIの色・雰囲気がリアルタイムで変化するデモ。

## セットアップ

### バックエンド

```bash
cd demo/backend
pip install fastapi uvicorn slowapi pydantic httpx
uvicorn main:app --reload --port 8000
```

### フロントエンド

```bash
cd demo/frontend
npm install
npm run dev
```

ブラウザで http://localhost:5173 を開く。

## 試し方

| 入力例 | 反応 |
|--------|------|
| 疲れた、しんどい | Serotonin↓ → 灰青・静か |
| ありがとう！最高 | Dopamine↑ → オレンジ・パーティクル |
| 締め切り 間に合わない | stress×2 → 彩度低・最小化 |
| 一緒に 家族 | Oxytocin↑ → ピンク暖色 |
| のんびり 落ち着く | GABA↑ → ラベンダー |

右下の「▸ NeuroState」でリアルタイム数値を確認できる。

## セキュリティ

- 入力: 200文字制限・制御文字除去（フロント＋バック二重バリデーション）
- レートリミット: 10req/秒/IP
- CORS: localhost:5173 のみ許可
- エラーに内部情報を含めない
- IME入力中はAPI送信しない
