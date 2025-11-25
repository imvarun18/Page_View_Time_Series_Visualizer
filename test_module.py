import unittest
import time_series_visualizer
import matplotlib.pyplot as plt


class TestTimeSeriesVisualizer(unittest.TestCase):
    
    def setUp(self):
        # This will be run before each test
        pass
    
    def test_line_plot_structure(self):
        """Test that draw_line_plot returns a figure"""
        fig = time_series_visualizer.draw_line_plot()
        self.assertIsNotNone(fig)
        self.assertTrue(hasattr(fig, 'axes'))
    
    def test_bar_plot_structure(self):
        """Test that draw_bar_plot returns a figure"""
        fig = time_series_visualizer.draw_bar_plot()
        self.assertIsNotNone(fig)
        self.assertTrue(hasattr(fig, 'axes'))
    
    def test_box_plot_structure(self):
        """Test that draw_box_plot returns a figure"""
        fig = time_series_visualizer.draw_box_plot()
        self.assertIsNotNone(fig)
        self.assertTrue(hasattr(fig, 'axes'))


if __name__ == '__main__':
    unittest.main()
