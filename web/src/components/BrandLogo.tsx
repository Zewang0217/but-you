import { useId } from "react";

type Props = {
  size?: number;
  className?: string;
};

/** ButYOU 品牌 mark — 极抽象：双圆交汇 */
export function BrandLogo({ size = 28, className = "brand-logo" }: Props) {
  const uid = useId().replace(/:/g, "");
  const fill = `by-fill-${uid}`;

  return (
    <svg
      className={className}
      width={size}
      height={size}
      viewBox="0 0 32 32"
      fill="none"
      xmlns="http://www.w3.org/2000/svg"
      aria-hidden
    >
      <defs>
        <linearGradient id={fill} x1="14" y1="8" x2="24" y2="24" gradientUnits="userSpaceOnUse">
          <stop stopColor="#60a5fa" />
          <stop offset="1" stopColor="#2563eb" />
        </linearGradient>
      </defs>

      <rect width="32" height="32" rx="8" fill="#171717" />
      <circle cx="12.5" cy="16.5" r="7.75" fill="#58a6ff" fillOpacity="0.28" />
      <circle cx="19.5" cy="15.5" r="7.75" fill={`url(#${fill})`} />
    </svg>
  );
}
