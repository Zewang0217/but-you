import type { FileAttachment } from "../types/chat";
import { useTranslation } from "../context/I18nProvider";

/** 文件类型 */
type FileType = "pdf" | "doc" | "sheet" | "slide" | "image" | "archive" | "text" | "generic";

function classifyFile(ext?: string): FileType {
  const e = (ext || "").toLowerCase();
  if (e === "pdf") return "pdf";
  if (["doc", "docx", "odt"].includes(e)) return "doc";
  if (["xls", "xlsx", "csv"].includes(e)) return "sheet";
  if (["ppt", "pptx"].includes(e)) return "slide";
  if (["png", "jpg", "jpeg", "gif", "svg", "webp"].includes(e)) return "image";
  if (["zip", "rar", "7z", "tar", "gz"].includes(e)) return "archive";
  if (["txt", "md", "log"].includes(e)) return "text";
  return "generic";
}

/** 内联 SVG 文件图标，currentColor 跟随主题 */
function FileIcon({ ext }: { ext?: string }) {
  const type = classifyFile(ext);
  const props = {
    width: 32,
    height: 32,
    viewBox: "0 0 32 32",
    fill: "none",
    stroke: "currentColor",
    strokeWidth: 1.8,
    strokeLinecap: "round" as const,
    strokeLinejoin: "round" as const,
    "aria-hidden": true as const,
  };

  switch (type) {
    case "pdf":
      return (
        <svg {...props}>
          <path d="M6 2v28a2 2 0 002 2h16a2 2 0 002-2V8l-7-6H8a2 2 0 00-2 0z" />
          <path d="M19 2v6h6" />
          <path d="M11 16h6" /><path d="M11 20h6" /><path d="M11 24h4" />
          <rect x="10" y="15" width="12" height="10" rx="1" opacity="0.3" />
        </svg>
      );

    case "doc":
      return (
        <svg {...props}>
          <path d="M6 2v28a2 2 0 002 2h16a2 2 0 002-2V8l-7-6H8a2 2 0 00-2 0z" />
          <path d="M19 2v6h6" />
          <path d="M13 14l-2 10" /><path d="M16 14l2 10" />
          <path d="M11 19h10" />
        </svg>
      );

    case "sheet":
      return (
        <svg {...props}>
          <rect x="4" y="6" width="24" height="20" rx="2" />
          <path d="M4 12h24" /><path d="M4 18h24" />
          <path d="M12 6v20" />
        </svg>
      );

    case "slide":
      return (
        <svg {...props}>
          <rect x="2" y="5" width="28" height="18" rx="2" />
          <path d="M8 28l3-8h10l3 8" /><path d="M12 5v-2" /><path d="M20 5v-2" />
          <rect x="10" y="9" width="12" height="6" rx="1" opacity="0.3" />
        </svg>
      );

    case "image":
      return (
        <svg {...props}>
          <rect x="3" y="5" width="26" height="22" rx="2" />
          <circle cx="11" cy="12" r="2.5" />
          <path d="M3 22l7-7 5 5 3-4 11 9" opacity="0.4" />
        </svg>
      );

    case "archive":
      return (
        <svg {...props}>
          <path d="M6 8h20l-2 18H8L6 8z" />
          <path d="M4 8h24v-4H4v4z" /><path d="M12 14v2" />
          <path d="M16 14v2" /><path d="M20 14v2" />
        </svg>
      );

    case "text":
      return (
        <svg {...props}>
          <path d="M6 4v24a2 2 0 002 2h16a2 2 0 002-2V8l-7-6H8a2 2 0 00-2 0z" />
          <path d="M19 2v6h6" />
          <path d="M11 16h10" /><path d="M11 20h8" /><path d="M11 24h6" />
        </svg>
      );

    default:
      return (
        <svg {...props}>
          <path d="M6 4v24a2 2 0 002 2h16a2 2 0 002-2V9l-6-5H8a2 2 0 00-2 0z" />
          <path d="M19 4v5h5" />
          <path d="M15 14l-3 4-2-2-4 4" />
          <circle cx="19" cy="17" r="1.5" />
        </svg>
      );
  }
}

/** 格式化文件大小 */
function formatSize(bytes?: number): string {
  if (bytes == null || bytes <= 0) return "";
  if (bytes < 1024) return `${bytes} B`;
  if (bytes < 1024 * 1024) return `${(bytes / 1024).toFixed(1)} KB`;
  return `${(bytes / (1024 * 1024)).toFixed(1)} MB`;
}

type Props = {
  attachment: FileAttachment;
};

export function FileCard({ attachment }: Props) {
  const { t } = useTranslation();
  const sizeLabel = formatSize(attachment.size);

  return (
    <a
      className="file-card"
      href={attachment.url}
      target="_blank"
      rel="noopener noreferrer"
      title={attachment.name}
    >
      <span className="file-card-icon">
        <FileIcon ext={attachment.ext} />
      </span>
      <span className="file-card-info">
        <span className="file-card-name">{attachment.name}</span>
        <span className="file-card-meta">
          {sizeLabel && (
            <>
              {sizeLabel}
              <span className="file-card-sep">·</span>
            </>
          )}
          {t("chat.fileDownload")}
        </span>
      </span>
    </a>
  );
}
