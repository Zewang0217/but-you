import { memo, useState, useCallback, useEffect, useRef, useMemo } from "react";
import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";
import mermaid from "mermaid";
import { useTranslation } from "../context/I18nProvider";

let _mermaidReady = false;

function ensureMermaid() {
  if (_mermaidReady) return;
  mermaid.initialize({
    startOnLoad: false,
    theme: "base",
    securityLevel: "strict",
    fontFamily: "system-ui, sans-serif",
  });
  _mermaidReady = true;
}

/** 复制图标（内联 SVG，currentColor） */
function CopyIcon() {
  return (
    <svg width="14" height="14" viewBox="0 0 24 24" fill="none"
      stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"
      aria-hidden="true"
    >
      <rect x="9" y="9" width="13" height="13" rx="2" ry="2" />
      <path d="M5 15H4a2 2 0 01-2-2V4a2 2 0 012-2h9a2 2 0 012 2v1" />
    </svg>
  );
}

/** 非 BNF 模式下的 Mermaid 渲染（避免 BNF 在 SVG 中产生不可访问的 `</svg>`） */
function MermaidBlock({ source }: { source: string }) {
  const id = useMemo(() => "mermaid-" + Math.random().toString(36).slice(2, 8), []);

  if (mermaid.parse) {
    try {
      mermaid.parse(source);
    } catch {
      return <pre className="md-pre"><code>{source}</code></pre>;
    }
  }

  return <MermaidRenderer id={id} source={source} />;
}

function MermaidRenderer({ id, source }: { id: string; source: string }) {
  const ref = useRef<HTMLDivElement>(null);

  useEffect(() => {
    ensureMermaid();
    const el = ref.current;
    if (!el) return;
    // 用临时容器，渲染后替换内容
    mermaid
      .render(id + "-svg", source)
      .then(({ svg }) => {
        el.innerHTML = svg;
      })
      .catch(() => {
        el.innerText = source;
      });
  }, [id, source]);

  return <div className="md-mermaid" ref={ref} />;
}

/** 代码块（带头部：语言标签 + 复制按钮；mermaid 特殊渲染为图表） */
function CodeBlock({ className, children }: any) {
  const { t } = useTranslation();
  const match = /language-(\w+)/.exec(className || "");
  const lang = match ? match[1] : "";
  const text = String(children).replace(/\n$/, "");
  const [copied, setCopied] = useState(false);

  const handleCopy = useCallback(() => {
    if (!navigator.clipboard?.writeText) return;
    navigator.clipboard.writeText(text).then(() => {
      setCopied(true);
      setTimeout(() => setCopied(false), 2000);
    }).catch(() => {
      /* 剪贴板不可用或被拒绝，静默忽略 */
    });
  }, [text]);

  const copyLabel = copied ? t("chat.copied") : t("chat.copy");

  // Mermaid 图表：解析源码 → 渲染 SVG
  if (lang === "mermaid") {
    return (
      <pre className="md-pre">
        <div className="md-code-head">
          <span className="md-code-lang">mermaid</span>
          <button type="button" className="md-code-copy" onClick={handleCopy}>
            <CopyIcon />
            <span>{copyLabel}</span>
          </button>
        </div>
        <MermaidBlock source={text} />
      </pre>
    );
  }

  return (
    <pre className="md-pre">
      <div className="md-code-head">
        <span className="md-code-lang">{lang}</span>
        <button type="button" className="md-code-copy" onClick={handleCopy}>
          <CopyIcon />
          <span>{copyLabel}</span>
        </button>
      </div>
      <code className={className}>
        {children}
      </code>
    </pre>
  );
}

const components = {
  pre: ({ children }: any) => <>{children}</>,
  code: CodeBlock as any,
  a: ({ href, children }: any) => (
    <a href={href} target="_blank" rel="noopener noreferrer">
      {children}
    </a>
  ),
  img: () => null as any,
};

type Props = { text: string };

function MarkdownMessageInner({ text }: Props) {
  if (!text) return null;
  return (
    <div className="md-body">
      <ReactMarkdown
        remarkPlugins={[remarkGfm]}
        skipHtml={true}
        components={components}
      >
        {text}
      </ReactMarkdown>
    </div>
  );
}

export const MarkdownMessage = memo(MarkdownMessageInner);
