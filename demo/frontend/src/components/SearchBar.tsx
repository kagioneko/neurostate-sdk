import { useState, useRef, useCallback } from "react";
import { useDebounce } from "../hooks/useDebounce";

const MAX_LENGTH = 200;

interface Props {
  onAnalyze: (text: string) => void;
  onReset: () => void;
  isLoading: boolean;
}

export function SearchBar({ onAnalyze, onReset, isLoading }: Props) {
  const [text, setText] = useState("");
  const isComposingRef = useRef(false);

  const debouncedText = useDebounce(text, 300);

  // デバウンス済みテキストが変わったら分析（IME composing中は除く）
  const prevDebounced = useRef("");
  if (debouncedText !== prevDebounced.current && !isComposingRef.current && debouncedText.trim()) {
    prevDebounced.current = debouncedText;
    onAnalyze(debouncedText);
  }

  const handleChange = useCallback((e: React.ChangeEvent<HTMLInputElement>) => {
    const val = e.target.value.slice(0, MAX_LENGTH);
    setText(val);
  }, []);

  const remaining = MAX_LENGTH - text.length;
  const isNearLimit = remaining <= 20;

  return (
    <div className="w-full max-w-2xl mx-auto">
      <div className="relative">
        <input
          type="text"
          value={text}
          onChange={handleChange}
          onCompositionStart={() => { isComposingRef.current = true; }}
          onCompositionEnd={() => {
            isComposingRef.current = false;
            if (text.trim()) onAnalyze(text);
          }}
          maxLength={MAX_LENGTH}
          placeholder="気分や検索ワードを入力してください…"
          className="w-full px-6 py-4 text-lg rounded-2xl border-2 border-white/40 bg-white/60 backdrop-blur-sm shadow-lg outline-none focus:border-white/80 transition-all duration-300 placeholder:text-gray-400"
          aria-label="感情分析テキスト入力"
        />
        {isLoading && (
          <div className="absolute right-4 top-1/2 -translate-y-1/2 w-5 h-5 border-2 border-gray-400 border-t-transparent rounded-full animate-spin" />
        )}
      </div>

      <div className="flex items-center justify-between mt-2 px-1">
        <span className={`text-sm ${isNearLimit ? "text-red-500 font-medium" : "text-gray-400"}`}>
          残り {remaining} 文字
        </span>
        <button
          onClick={onReset}
          className="text-sm text-gray-400 hover:text-gray-600 transition-colors underline underline-offset-2"
          type="button"
        >
          リセット
        </button>
      </div>
    </div>
  );
}
