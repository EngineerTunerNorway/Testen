# Extension Icons

This directory should contain the extension icons in the following sizes:
- icon16.png (16x16 pixels)
- icon48.png (48x48 pixels)
- icon128.png (128x128 pixels)

## Creating Icons

You can create icons using any image editor. The icon should represent security/protection.

Recommended design:
- A shield with a checkmark or lock symbol
- Use colors: Purple (#667eea) and red (#dc3545) to match the extension theme

## Quick Icon Generation

If you need placeholder icons quickly, you can:

1. Use an online icon generator like:
   - https://www.favicon-generator.org/
   - https://icon.kitchen/

2. Or create them programmatically using a tool like ImageMagick:
   ```bash
   # Install ImageMagick if needed
   sudo apt-get install imagemagick

   # Create simple colored squares as placeholders
   convert -size 16x16 xc:#667eea icon16.png
   convert -size 48x48 xc:#667eea icon48.png
   convert -size 128x128 xc:#667eea icon128.png
   ```

3. For now, the extension will work without icons, but Chrome will show a default extension icon.
