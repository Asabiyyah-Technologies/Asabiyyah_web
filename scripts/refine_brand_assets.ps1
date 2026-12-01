<#
.SYNOPSIS
    Refines the original Asabiyyah Technologies Ltd logo master into crisp,
    halo-free transparent PNGs and institutional OG social cards using .NET System.Drawing.
#>
$ErrorActionPreference = "Stop"
Add-Type -AssemblyName System.Drawing

$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$RepoRoot  = Split-Path -Parent $ScriptDir
$BrandDir  = Join-Path $RepoRoot "public\assets\brand"
$MasterPng = Join-Path $BrandDir "asabiyyah-logo-master.png"

if (-not (Test-Path $MasterPng)) {
    throw "Master logo not found at: $MasterPng"
}

$CSharpSource = @"
using System;
using System.Drawing;
using System.Drawing.Drawing2D;
using System.Drawing.Imaging;
using System.Drawing.Text;
using System.Runtime.InteropServices;

public static class BrandRefiner
{
    public static Bitmap RemoveWhiteBackgroundWithUnpremultiply(Bitmap src)
    {
        int w = src.Width;
        int h = src.Height;
        Bitmap src32 = new Bitmap(w, h, PixelFormat.Format32bppArgb);
        using (Graphics g = Graphics.FromImage(src32))
        {
            g.DrawImage(src, 0, 0, w, h);
        }

        Rectangle rect = new Rectangle(0, 0, w, h);
        BitmapData data = src32.LockBits(rect, ImageLockMode.ReadWrite, PixelFormat.Format32bppArgb);
        int bytes = Math.Abs(data.Stride) * h;
        byte[] pixels = new byte[bytes];
        Marshal.Copy(data.Scan0, pixels, 0, bytes);

        for (int i = 0; i < bytes; i += 4)
        {
            byte b = pixels[i];
            byte g = pixels[i + 1];
            byte r = pixels[i + 2];

            int m = Math.Min(r, Math.Min(g, b));
            int M = Math.Max(r, Math.Max(g, b));

            if (m >= 247 && M >= 248)
            {
                pixels[i + 3] = 0;
                pixels[i] = 0;
                pixels[i + 1] = 0;
                pixels[i + 2] = 0;
            }
            else if (m <= 42)
            {
                pixels[i + 3] = 255;
            }
            else
            {
                // Anti-aliased boundary pixel over white (255,255,255):
                // Estimate alpha cleanly and un-premultiply white halo
                double a = (249.0 - m) / (249.0 - 42.0);
                if (a < 0.0) a = 0.0;
                if (a > 1.0) a = 1.0;

                if (a <= 0.02)
                {
                    pixels[i + 3] = 0;
                    pixels[i] = 0;
                    pixels[i + 1] = 0;
                    pixels[i + 2] = 0;
                }
                else
                {
                    int nb = Clamp((int)Math.Round((b - 255.0 * (1.0 - a)) / a));
                    int ng = Clamp((int)Math.Round((g - 255.0 * (1.0 - a)) / a));
                    int nr = Clamp((int)Math.Round((r - 255.0 * (1.0 - a)) / a));
                    int na = Clamp((int)Math.Round(a * 255.0));

                    pixels[i] = (byte)nb;
                    pixels[i + 1] = (byte)ng;
                    pixels[i + 2] = (byte)nr;
                    pixels[i + 3] = (byte)na;
                }
            }
        }

        Marshal.Copy(pixels, 0, data.Scan0, bytes);
        src32.UnlockBits(data);
        return src32;
    }

    private static int Clamp(int v)
    {
        return v < 0 ? 0 : (v > 255 ? 255 : v);
    }

    public static Rectangle FindTightBounds(Bitmap bmp, int yMin, int yMax, int alphaThreshold = 8)
    {
        int minX = bmp.Width, maxX = -1, minY = bmp.Height, maxY = -1;
        for (int y = Math.Max(0, yMin); y <= Math.Min(bmp.Height - 1, yMax); y++)
        {
            for (int x = 0; x < bmp.Width; x++)
            {
                if (bmp.GetPixel(x, y).A > alphaThreshold)
                {
                    if (x < minX) minX = x;
                    if (x > maxX) maxX = x;
                    if (y < minY) minY = y;
                    if (y > maxY) maxY = y;
                }
            }
        }
        if (maxX < minX || maxY < minY)
            return Rectangle.Empty;
        return new Rectangle(minX, minY, maxX - minX + 1, maxY - minY + 1);
    }

    public static Bitmap RenderSquareAsset(Bitmap src, Rectangle srcRect, int targetSize, double paddingRatio, Color? bgColor)
    {
        Bitmap dst = new Bitmap(targetSize, targetSize, PixelFormat.Format32bppArgb);
        using (Graphics g = Graphics.FromImage(dst))
        {
            ConfigureHighQuality(g);
            if (bgColor.HasValue)
            {
                g.Clear(bgColor.Value);
            }
            else
            {
                g.Clear(Color.Transparent);
            }

            float avail = targetSize * (float)(1.0 - 2.0 * paddingRatio);
            float scale = Math.Min(avail / srcRect.Width, avail / srcRect.Height);
            float drawW = srcRect.Width * scale;
            float drawH = srcRect.Height * scale;
            float drawX = (targetSize - drawW) / 2.0f;
            float drawY = (targetSize - drawH) / 2.0f;

            g.DrawImage(src, new RectangleF(drawX, drawY, drawW, drawH), srcRect, GraphicsUnit.Pixel);
        }
        return dst;
    }

    public static Bitmap CropTightWithPadding(Bitmap src, Rectangle srcRect, int padX, int padY, int? targetHeight = null)
    {
        int outW = srcRect.Width + padX * 2;
        int outH = srcRect.Height + padY * 2;
        if (targetHeight.HasValue && targetHeight.Value > 0)
        {
            double ratio = (double)targetHeight.Value / outH;
            outH = targetHeight.Value;
            outW = (int)Math.Round(outW * ratio);
            padX = (int)Math.Round(padX * ratio);
            padY = (int)Math.Round(padY * ratio);
        }

        Bitmap dst = new Bitmap(outW, outH, PixelFormat.Format32bppArgb);
        using (Graphics g = Graphics.FromImage(dst))
        {
            ConfigureHighQuality(g);
            g.Clear(Color.Transparent);
            g.DrawImage(src, new Rectangle(padX, padY, outW - 2 * padX, outH - 2 * padY), srcRect, GraphicsUnit.Pixel);
        }
        return dst;
    }

    public static Bitmap RenderHorizontalLockup(Bitmap markBmp, Bitmap wordmarkBmp)
    {
        int W = 940;
        int H = 240;
        Bitmap dst = new Bitmap(W, H, PixelFormat.Format32bppArgb);
        using (Graphics g = Graphics.FromImage(dst))
        {
            ConfigureHighQuality(g);
            g.Clear(Color.Transparent);

            // Emblem left (196x196 centered vertically)
            int markSize = 196;
            int markX = 16;
            int markY = (H - markSize) / 2;
            g.DrawImage(markBmp, new Rectangle(markX, markY, markSize, markSize));

            // Original ASABIYYAH wordmark right
            int textLeft = 242;
            int wmTargetH = 88;
            int wmTargetW = (int)Math.Round(wordmarkBmp.Width * ((double)wmTargetH / wordmarkBmp.Height));
            int wmY = 38;
            g.DrawImage(wordmarkBmp, new Rectangle(textLeft, wmY, wmTargetW, wmTargetH));

            // TECHNOLOGIES (Gold) + LTD (Navy) evenly justified to span under ASABIYYAH
            int subY = 138;
            Color goldColor = Color.FromArgb(200, 150, 12); // #C8960C
            Color navyColor = Color.FromArgb(10, 25, 47);   // #0A192F
            DrawFullWidthSubtitle(g, "TECHNOLOGIES", "LTD", textLeft + 6, wmTargetW - 12, subY, 31f, goldColor, navyColor);

            // Signature Gold Diamond Divider bar matching master logo
            int divY = 194;
            int cx = textLeft + wmTargetW / 2;
            using (Pen goldPen = new Pen(goldColor, 2.2f))
            {
                g.DrawLine(goldPen, textLeft + 4, divY, cx - 22, divY);
                g.DrawLine(goldPen, cx + 22, divY, textLeft + wmTargetW - 4, divY);
            }
            using (SolidBrush goldBrush = new SolidBrush(goldColor))
            {
                Point[] diamond = new Point[]
                {
                    new Point(cx, divY - 8),
                    new Point(cx + 8, divY),
                    new Point(cx, divY + 8),
                    new Point(cx - 8, divY)
                };
                g.FillPolygon(goldBrush, diamond);
            }
        }
        return dst;
    }

    public static Bitmap RenderOgCard(Bitmap markBmp, Bitmap wordmarkBmp)
    {
        int W = 1200;
        int H = 630;
        Bitmap dst = new Bitmap(W, H, PixelFormat.Format24bppRgb);
        using (Graphics g = Graphics.FromImage(dst))
        {
            ConfigureHighQuality(g);
            Color navyDark = Color.FromArgb(10, 25, 47);     // #0A192F
            Color navyMid  = Color.FromArgb(13, 43, 78);     // #0D2B4E
            Color gold     = Color.FromArgb(200, 150, 12);   // #C8960C
            Color slate600 = Color.FromArgb(71, 85, 105);    // #475569
            Color slate400 = Color.FromArgb(100, 116, 139);  // #64748B

            // Crisp architectural white -> soft slate subtle gradient background
            using (LinearGradientBrush bgBrush = new LinearGradientBrush(
                new Rectangle(0, 0, W, H),
                Color.White,
                Color.FromArgb(244, 247, 252),
                LinearGradientMode.ForwardDiagonal))
            {
                g.FillRectangle(bgBrush, 0, 0, W, H);
            }

            // Subtle geometric corner accents
            using (Pen gridPen = new Pen(Color.FromArgb(24, 13, 43, 78), 1f))
            {
                for (int x = 840; x <= W; x += 48)
                    g.DrawLine(gridPen, x, 0, x, H);
                for (int y = 0; y <= H; y += 48)
                    g.DrawLine(gridPen, 840, y, W, y);
            }

            // Top institutional accent bar (Navy + Gold trim)
            using (SolidBrush bNavy = new SolidBrush(navyDark))
                g.FillRectangle(bNavy, 0, 0, W, 14);
            using (SolidBrush bGold = new SolidBrush(gold))
                g.FillRectangle(bGold, 0, 14, 340, 4);

            // Refined original circular emblem on left
            int markSize = 230;
            g.DrawImage(markBmp, new Rectangle(90, 118, markSize, markSize));

            // Vertical divider
            using (Pen vPen = new Pen(Color.FromArgb(226, 232, 240), 2f))
                g.DrawLine(vPen, 365, 122, 365, 342);

            // Refined ASABIYYAH wordmark + TECHNOLOGIES LTD
            int rx = 410;
            int wmH = 82;
            int wmW = (int)Math.Round(wordmarkBmp.Width * ((double)wmH / wordmarkBmp.Height));
            g.DrawImage(wordmarkBmp, new Rectangle(rx, 130, wmW, wmH));

            DrawFullWidthSubtitle(g, "TECHNOLOGIES", "LTD", rx + 5, wmW - 10, 224, 29f, gold, navyDark);

            // Tagline directly under logo lockup
            using (Font mottoFont = new Font("Segoe UI", 26f, FontStyle.Bold, GraphicsUnit.Pixel))
            using (SolidBrush bMotto = new SolidBrush(navyMid))
            {
                g.DrawString("Building Technology That Matters.", mottoFont, bMotto, rx + 2, 290);
            }

            // Gold diamond separator spanning card width
            int divY = 398;
            using (Pen gPen = new Pen(Color.FromArgb(180, 200, 150, 12), 2f))
            {
                g.DrawLine(gPen, 90, divY, 580, divY);
                g.DrawLine(gPen, 620, divY, W - 90, divY);
            }
            using (SolidBrush gBrush = new SolidBrush(gold))
            {
                Point[] d = new Point[]
                {
                    new Point(600, divY - 9),
                    new Point(609, divY),
                    new Point(600, divY + 9),
                    new Point(591, divY)
                };
                g.FillPolygon(gBrush, d);
            }

            // Service capabilities line
            using (Font capFont = new Font("Segoe UI", 22f, FontStyle.Regular, GraphicsUnit.Pixel))
            using (SolidBrush bCap = new SolidBrush(slate600))
            {
                g.DrawString("Custom Enterprise Software  ·  Applied AI Systems  ·  Process Automation  ·  Offline-First Infrastructure", capFont, bCap, 90, 434);
            }

            // Bottom statutory strip
            using (SolidBrush footBg = new SolidBrush(navyDark))
                g.FillRectangle(footBg, 0, H - 96, W, 96);

            using (Font fBold = new Font("Segoe UI", 19f, FontStyle.Bold, GraphicsUnit.Pixel))
            using (Font fMono = new Font("Consolas", 19f, FontStyle.Bold, GraphicsUnit.Pixel))
            using (SolidBrush bWhite = new SolidBrush(Color.White))
            using (SolidBrush bGold = new SolidBrush(Color.FromArgb(200, 169, 81)))
            {
                g.DrawString("ASABIYYAH TECHNOLOGIES LTD   |   FEDERAL REPUBLIC OF NIGERIA   ·   RC 9918400", fBold, bWhite, 90, H - 62);
                g.DrawString("www.asabiyyah.com", fMono, bGold, W - 300, H - 62);
            }
        }
        return dst;
    }

    private static void DrawFullWidthSubtitle(Graphics g, string part1, string part2, float leftX, float totalWidth, float y, float pxSize, Color c1, Color c2)
    {
        using (Font font = new Font("Segoe UI", pxSize, FontStyle.Bold, GraphicsUnit.Pixel))
        using (SolidBrush brush1 = new SolidBrush(c1))
        using (SolidBrush brush2 = new SolidBrush(c2))
        using (StringFormat fmt = StringFormat.GenericTypographic)
        {
            fmt.FormatFlags |= StringFormatFlags.MeasureTrailingSpaces;
            float sumWidths = 0f;
            string combined = part1 + part2;
            for (int i = 0; i < combined.Length; i++)
            {
                sumWidths += g.MeasureString(combined[i].ToString(), font, 1000, fmt).Width;
            }
            // Total gaps: 14 intervals across letters + 1 extra word-space multiplier between part1 and part2
            int letterIntervals = (part1.Length - 1) + (part2.Length - 1);
            float wordGapMultiplier = 2.6f;
            float tracking = Math.Max(4f, (totalWidth - sumWidths) / (letterIntervals + wordGapMultiplier));

            float curX = leftX;
            for (int i = 0; i < part1.Length; i++)
            {
                string ch = part1[i].ToString();
                g.DrawString(ch, font, brush1, curX, y, fmt);
                curX += g.MeasureString(ch, font, 1000, fmt).Width + tracking;
            }
            curX += tracking * (wordGapMultiplier - 1.0f);
            for (int i = 0; i < part2.Length; i++)
            {
                string ch = part2[i].ToString();
                g.DrawString(ch, font, brush2, curX, y, fmt);
                curX += g.MeasureString(ch, font, 1000, fmt).Width + tracking;
            }
        }
    }

    private static void ConfigureHighQuality(Graphics g)
    {
        g.InterpolationMode = InterpolationMode.HighQualityBicubic;
        g.SmoothingMode = SmoothingMode.HighQuality;
        g.PixelOffsetMode = PixelOffsetMode.HighQuality;
        g.CompositingQuality = CompositingQuality.HighQuality;
        g.TextRenderingHint = TextRenderingHint.AntiAliasGridFit;
    }
}
"@

Add-Type -TypeDefinition $CSharpSource -ReferencedAssemblies System.Drawing

$rawMaster = New-Object System.Drawing.Bitmap($MasterPng)
$cleanMaster = [BrandRefiner]::RemoveWhiteBackgroundWithUnpremultiply($rawMaster)
$rawMaster.Dispose()

# Exact dynamic bounding boxes inside 1254x1254 clean master
$emblemRect   = [BrandRefiner]::FindTightBounds($cleanMaster, 200, 680, 10)
$wordmarkRect = [BrandRefiner]::FindTightBounds($cleanMaster, 690, 845, 10)

Write-Output ("Exact Emblem Rect  : X={0}, Y={1}, W={2}, H={3}" -f $emblemRect.X, $emblemRect.Y, $emblemRect.Width, $emblemRect.Height)
Write-Output ("Exact Wordmark Rect: X={0}, Y={1}, W={2}, H={3}" -f $wordmarkRect.X, $wordmarkRect.Y, $wordmarkRect.Width, $wordmarkRect.Height)

# 1. Square transparent emblem marks (512, 192, 32)
$mark512 = [BrandRefiner]::RenderSquareAsset($cleanMaster, $emblemRect, 512, 0.04, $null)
$mark512.Save((Join-Path $BrandDir "asabiyyah-mark.png"), [System.Drawing.Imaging.ImageFormat]::Png)

$mark192 = [BrandRefiner]::RenderSquareAsset($cleanMaster, $emblemRect, 192, 0.04, $null)
$mark192.Save((Join-Path $BrandDir "asabiyyah-mark-192.png"), [System.Drawing.Imaging.ImageFormat]::Png)
$mark192.Dispose()

$mark32 = [BrandRefiner]::RenderSquareAsset($cleanMaster, $emblemRect, 32, 0.04, $null)
$mark32.Save((Join-Path $BrandDir "asabiyyah-mark-32.png"), [System.Drawing.Imaging.ImageFormat]::Png)
$mark32.Dispose()

# 2. Apple Touch Icon (180x180 opaque crisp white background)
$appleIcon = [BrandRefiner]::RenderSquareAsset($cleanMaster, $emblemRect, 180, 0.11, [System.Drawing.Color]::White)
$appleIcon.Save((Join-Path $BrandDir "apple-touch-icon.png"), [System.Drawing.Imaging.ImageFormat]::Png)
$appleIcon.Dispose()

# 3. Transparent ASABIYYAH wordmark (tight crop, height=130px)
$wordmarkPng = [BrandRefiner]::CropTightWithPadding($cleanMaster, $wordmarkRect, 6, 4, 130)
$wordmarkPng.Save((Join-Path $BrandDir "asabiyyah-wordmark.png"), [System.Drawing.Imaging.ImageFormat]::Png)

# 4. Horizontal corporate lockup (transparent 1040x240)
$horizPng = [BrandRefiner]::RenderHorizontalLockup($mark512, $wordmarkPng)
$horizPng.Save((Join-Path $BrandDir "asabiyyah-horizontal.png"), [System.Drawing.Imaging.ImageFormat]::Png)
$horizPng.Dispose()

# 5. Institutional Open Graph 1200x630 social card
$ogPng = [BrandRefiner]::RenderOgCard($mark512, $wordmarkPng)
$ogPng.Save((Join-Path $BrandDir "og-asabiyyah.png"), [System.Drawing.Imaging.ImageFormat]::Png)
$ogPng.Dispose()

$mark512.Dispose()
$wordmarkPng.Dispose()
$cleanMaster.Dispose()

Write-Output "Refined brand assets generated successfully in: $BrandDir"
