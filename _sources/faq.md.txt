# Frequently Asked Questions

## General

**Q: Do I need prior Python experience?**

No. Module 2 provides a complete Python refresher for beginners.

**Q: How long does the course take?**

The structured curriculum is designed for 40 days, but you can learn at your own pace.

**Q: Is this course free?**

Yes, this is an open-source educational resource under the MIT License.

## Technical

**Q: What Python version do I need?**

Python 3.9 or higher is required. We recommend Python 3.11.

**Q: Can I use Anaconda instead of pip?**

Yes. Use the provided `environment.yml` file with conda.

**Q: How do I update the course?**

```bash
git pull origin main
pip install -r requirements.txt --upgrade
```

## Pandas

**Q: What's the difference between Series and DataFrame?**

A Series is a 1D labeled array (like a column). A DataFrame is a 2D labeled data structure (like a spreadsheet).

**Q: How do I handle large datasets?**

Use `chunksize` parameter in `pd.read_csv()`, optimize dtypes, and use vectorized operations.

**Q: What's the best way to learn Pandas?**

Practice with real datasets, follow the course modules sequentially, and complete all exercises.

## Course Content

**Q: Can I contribute to this course?**

Yes! See the CONTRIBUTING.md file for guidelines.

**Q: Are the datasets real?**

Yes, datasets are sourced from real public data sources and simplified for learning.

**Q: Can I use this course for teaching?**

Absolutely. The materials are designed for self-study, workshops, and university teaching.
