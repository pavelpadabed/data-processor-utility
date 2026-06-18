# Data Processor Utility

## Overview

Data Processor Utility is a lightweight data processing pipeline for cleaning, transforming, and exporting CSV datasets.

It automates repetitive data preparation tasks, helping users convert inconsistent and error-prone CSV files into clean, structured datasets ready for further analysis, import, or reporting.

---

## Problem

Real-world CSV files often contain:

- duplicate rows;
- empty rows;
- inconsistent formatting;
- leading and trailing whitespace;
- malformed records.

Cleaning such files manually is repetitive and error-prone.

---

## MVP Goals

### Input

- CSV file

### Output

- Clean CSV
- JSON export
- Processing report

---

## Pipeline

ReadProcessor

↓

ValidateProcessor

↓

NormalizeProcessor

↓

DeduplicateProcessor

↓

ExportProcessor

↓

ReportProcessor

---

## Architecture Principles

- Processor-based architecture
- Localized changes
- Localized bug detection
- Generic data processing
- No business-specific assumptions

---

## Current Status

Architecture phase completed.

Next step:

Pipeline Contract & DTO Design.