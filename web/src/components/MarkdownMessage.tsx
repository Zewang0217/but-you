import { memo } from "react";
import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";

/** 代码块渲染 */
function CodeBlock({ node, className, children, ...rest }: any) {
  const match = /language-(\w+)/.exec(className || "");
  const lang = match ? match[1] : "";
  return (
    <pre className="md-pre">
      {lang && <span className="md-code-lang">{lang}</span>}
      <code className={className} {...rest}>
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
