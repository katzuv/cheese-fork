# CheeseFork

![logo](logo.png)

A scheduling helper web application for Technion students.

## Holiday Filtering

CheeseFork automatically filters out non-study days from exported calendar files. The system:

- Fetches Technion's academic calendar weekly via GitHub Actions
- Extracts dates marked with "אין לימודים" or "אין פעילות"
- Excludes these dates from recurring calendar events using EXDATE

### Manual Date Additions

To manually add additional non-study dates, edit `break-days.js`:

```javascript
var breakDays = {
    ts: '2024-01-15T10:30:00',
    list: ['20240115', '20240116'], // Auto-fetched dates
    manual: ['20240220', '20240221'] // Add your dates here in YYYYMMDD format
};
```

The manual additions will be preserved when the GitHub Action updates the automatic list.
