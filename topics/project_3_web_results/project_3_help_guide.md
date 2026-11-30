# PROJECT-03 – Overview and Help Guide

**CS 111 – Introduction to Computer Science**

## 1. Getting Started

The [`project3_demo`](https://proflehman.github.io/cs111/topics/project_3_web_results/demo/index.html) website presents results from a fictional technology survey of 25 college students. Use the sample files as a starting point for presenting your own Project 02 data and findings.

**Make the website your own!** Experiment with HTML, CSS, and Chart.js. Customize the appearance and select chart types that best communicate your results.

**Sample website and source files (including ZIP):** See files posted on GitHub.(https://github.com/ProfLehman/cs111/tree/main/topics/project_3_web_results/demo)

- Download the ZIP file and extract all six files into a project folder or you can download individually.
- Open `index.html` in your web browser.
- Use a text or code editor to modify the files.
- Save changes and refresh the browser frequently.

## 2. Understanding and Modifying Your Files

Keep all six files in the same folder. Replace the sample content with your own information.

| File | What to Update |
| --- | --- |
| `index.html` | Project purpose, research questions, and prediction. |
| `analysis.html` | Data collection, number of responses, Excel analysis, and CSV download link. |
| `charts.html` | Three charts based on your actual Project 02 results. |
| `results.html` | Findings, conclusions, and limitations. |
| `style.css` | Shared formatting and your own visual style. |
| `data.csv` | Cleaned, public-use copy of your survey data. |

## 3. Working with HTML and CSS

**HTML** organizes the content of a web page.

| HTML Tag | Purpose |
| --- | --- |
| `<title>` | Browser tab title |
| `<h1>`, `<h2>`, `<h3>` | Headings |
| `<p>` | Paragraph |
| `<ul>`, `<ol>`, `<li>` | Bulleted and numbered lists |
| `<a>` | Link to another page or file |
| `<hr>` | Horizontal dividing line |

Keep the navigation links on every page.

**CSS** controls the appearance of a web page. Each HTML page references the same stylesheet:

```html
<link rel="stylesheet" href="style.css">
```

Modify existing CSS or add your own properties. Experiment with the following:

- `background-color` – background color
- `color` – text color
- `font-family` – font type
- `font-size` – text size
- `margin` – space outside an element
- `padding` – space inside an element
- `border` – border around an element
- `text-align` – text alignment

Use at least five different CSS properties and maintain consistent formatting across all four pages.

## 4. Preparing Your Public-Use Data

Make a copy of your survey data in Excel. Remove names, email addresses, and other identifying information, including details in free-text responses.

Save the cleaned data as `data.csv` (CSV UTF-8), replacing the sample file. Test the download link.

**Do not upload your original data containing identifying information to GitHub.**

## 5. Working with Chart.js

The sample `charts.html` contains three Chart.js charts. Modify the code to display your actual Excel results. Keep the Chart.js library reference and use a unique canvas ID for each chart.

The following are examples of Chart.js settings found in the sample website:

```javascript
type: 'bar',
```

```javascript
labels: ['Mac', 'Windows'],
datasets: [{
    label: 'Number of Students',
    data: [10, 15]
}]
```

- `type` – selects the chart type.
- `labels` – identifies the categories.
- `data` – contains numerical values in the same order as the labels.
- `label` – describes the dataset.
- `options` – controls chart titles, legends, and other settings.

**Choose your own chart types rather than simply copying the demonstration.** Select chart types that best communicate your data and findings.

| Chart Type | Good For |
| --- | --- |
| `bar` | Comparing categories, counts, or averages |
| `pie` | Showing proportions of a whole |
| `doughnut` | Showing proportions of a whole |
| `line` | Showing trends over time or ordered values |
| `scatter` | Exploring relationships between two numeric variables |

- Create three charts using at least two different chart types.
- Experiment with chart colors and dimensions.
- Update chart titles, labels, and legends.
- Some chart types require different data structures or options.
- Enter your calculated Excel values manually. JavaScript does not need to read the CSV file.

## 6. Publishing Your Website Using GitHub Pages

1. Log in to GitHub and create a new public repository.
2. Upload all six files to the repository root (not the ZIP file) and commit your changes.
3. Select **Settings → Pages**.
4. Under **Build and deployment**, select **Deploy from a branch**.
5. Select the `main` branch and `/(root)` folder, then click **Save**.
6. Open the published website when available.
7. Test all pages, charts, and the CSV download.
8. Upload updated files if you make additional changes.

Submit the **public website URL** in Moodle, not the repository URL.

Your website URL should look similar to:

`https://username.github.io/project03/`

## 7. Final Checklist

- [ ] Four HTML pages with my own content, page titles, and working navigation.
- [ ] Customized shared CSS with at least five different properties.
- [ ] Clean public-use CSV file and working download link.
- [ ] Three Chart.js charts displaying my actual results.
- [ ] At least two different chart types.
- [ ] Descriptive chart titles, labels, and legends as appropriate.
- [ ] All pages tested using the public GitHub Pages URL.
- [ ] Public website URL submitted through Moodle.

## Additional Resources

- [W3Schools – HTML Tutorial](https://www.w3schools.com/html/)
- [W3Schools – CSS Tutorial](https://www.w3schools.com/css/)
- [Chart.js Documentation](https://www.chartjs.org/docs/)
- [GitHub Pages Quickstart](https://docs.github.com/en/pages/quickstart)

**AI Tools:** You may use AI to assist with modifying and debugging code, but you must understand and be able to explain your submitted work.

-- end --
