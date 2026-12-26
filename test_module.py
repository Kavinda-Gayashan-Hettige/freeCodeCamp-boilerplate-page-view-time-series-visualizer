import unittest
import matplotlib as mpl
import time_series_visualizer


class DataCleaningTestCase(unittest.TestCase):
    def test_data_clean(self):
        actual = int(time_series_visualizer.df.count().iloc[0])
        expected = 1238
        self.assertEqual(actual, expected, 'Expected DataFrame count after cleaning to be 1238.')


class LinePlotTestCase(unittest.TestCase):
    def setUp(self):
        self.fig = time_series_visualizer.draw_line_plot()
        self.ax = self.fig.axes[0]

    def test_line_plot_title(self):
        actual = self.ax.get_title()
        expected = 'Daily freeCodeCamp Forum Page Views 5/2016-12/2019'
        self.assertEqual(actual, expected, 'Expected line plot title to match.')

    def test_line_plot_labels(self):
        actual = self.ax.get_xlabel()
        expected = 'Date'
        self.assertEqual(actual, expected, 'Expected line plot xlabel to be "Date".')
        actual = self.ax.get_ylabel()
        expected = 'Page Views'
        self.assertEqual(actual, expected, 'Expected line plot ylabel to be "Page Views".')


class BarPlotTestCase(unittest.TestCase):
    def setUp(self):
        self.fig = time_series_visualizer.draw_bar_plot()
        self.ax = self.fig.axes[0]

    def test_bar_plot_legend_labels(self):
        actual = [text.get_text() for text in self.ax.get_legend().get_texts()]
        expected = [
            'January', 'February', 'March', 'April', 'May', 'June',
            'July', 'August', 'September', 'October', 'November', 'December',
        ]
        self.assertEqual(actual, expected, 'Expected bar plot legend labels to be month names.')

    def test_bar_plot_labels(self):
        actual = self.ax.get_xlabel()
        expected = 'Years'
        self.assertEqual(actual, expected, 'Expected bar plot xlabel to be "Years".')
        actual = self.ax.get_ylabel()
        expected = 'Average Page Views'
        self.assertEqual(actual, expected, 'Expected bar plot ylabel to be "Average Page Views".')


class BoxPlotTestCase(unittest.TestCase):
    def setUp(self):
        self.fig = time_series_visualizer.draw_box_plot()
        self.axes = self.fig.axes

    def test_box_plot_number(self):
        actual = len(self.axes)
        self.assertEqual(actual, 2, 'Expected two box plots.')

    def test_box_plot_labels(self):
        expected_titles = [
            'Year-wise Box Plot (Trend)',
            'Month-wise Box Plot (Seasonality)',
        ]
        actual_titles = [ax.get_title() for ax in self.axes]
        self.assertEqual(actual_titles, expected_titles, 'Expected box plot titles to match.')

        self.assertEqual(self.axes[0].get_xlabel(), 'Year')
        self.assertEqual(self.axes[0].get_ylabel(), 'Page Views')
        self.assertEqual(self.axes[1].get_xlabel(), 'Month')
        self.assertEqual(self.axes[1].get_ylabel(), 'Page Views')

        month_labels = [t.get_text() for t in self.axes[1].get_xticklabels()]
        expected_months = [
            'Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
            'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec',
        ]
        self.assertEqual(month_labels, expected_months, 'Expected month labels to start at Jan.')


if __name__ == '__main__':
    unittest.main()