


# Sneaky Scrape

Sneaky Scrape is a lightweight and efficient web scraping utility created as a personal side project by Kamil Szwed. It is designed to automate data extraction from websites for research, analysis, or personal use.

## Features

- Easy-to-configure scraping targets
- Support for dynamic content and pagination
- Headless browser automation with Puppeteer or Playwright (optional)
- Output to JSON, CSV, or custom formats
- Modular script structure for extending functionality

## Getting Started

### Prerequisites

- Node.js (v18+ recommended)
- npm or yarn

### Installation

```bash
git clone https://github.com/szwedk/sneaky-scrape.git
cd sneaky-scrape
npm install
```

### Usage

Update the configuration or script logic for your target site, then run:

```bash
node index.js
```

You can modify selectors and logic inside the `scraper/` directory.

## Folder Structure

```
sneaky-scrape/
├── scraper/         # Custom scraping logic
├── data/            # Output results
├── utils/           # Utility functions
├── .env             # Environment variables (e.g., API keys)
├── index.js         # Entry point
└── README.md        # Project documentation
```

## Contributing

This is a solo side project, but feel free to fork and adapt.

## License

MIT

---

Built with curiosity and caffeine ☕ by Kamil Szwed.