SUPER PRIORITY EXPRESS — fictional holiday tracking

Deploy
1. Upload index.html to a directory on your existing HTTPS website.
2. The supplied sticker QR points to:
   https://nmlinks.us/Tracking/?tracking=HOHOHO20261225
   Use that exact path and capitalization, or regenerate the label for your URL.
3. Open the URL on your phone and scan the printed QR to confirm.

The page is static HTML with no server, analytics, or external assets required.
The tracking history is fictional. It includes only the name and locality shown
on the label, without a street address. Anyone with the URL can see it.

Printing
Print Super-Priority-Express-Letter.pdf on US Letter at Actual Size / 100%.
The crop marks enclose a 6 x 6 inch sticker. Or use
Super-Priority-Express-6x6.pdf on a 6 x 6 inch sheet. The PNG is 1800 x 1800
pixels at the intended 300 dpi. Avoid fit-to-page scaling.

Change the destination or tracking code
Install Python 3 and reportlab (pip install reportlab). From this directory run:
  python3 generate-label.py --base-url https://example.com/your-folder/ --tracking HOHOHO20261225
The output folder contains new PDFs and a matching index.html. Optional PNG
export requires PyMuPDF (pip install pymupdf). Upload the generated index.html
and print the new label. The script supports HTTPS URLs and tracking codes of
4–32 letters, digits or hyphens.

The included Barlow font is distributed under fonts/Barlow-OFL.txt.
This is a novelty label with no postage value. Keep it clear of any actual
postage, mailing address, and postal barcodes if using a USPS envelope.
