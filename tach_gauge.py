from kivy.uix.widget import Widget
from kivy.properties import NumericProperty, AliasProperty


class TachGauge(Widget):
    # Input RPM values
    rpm = NumericProperty(0.0)
    min_rpm = NumericProperty(0.0)
    max_rpm = NumericProperty(8500.0)

    # Layout tuning (set in kv)
    bar_pad_x = NumericProperty(0.0)
    bar_y_factor = NumericProperty(0.70)
    bar_h_factor = NumericProperty(0.10)

    def _get_p(self) -> float:
        """Normalized RPM progress (0..1), clamped."""
        try:
            rpm = float(self.rpm or 0.0)
        except Exception:
            rpm = 0.0

        try:
            mn = float(self.min_rpm or 0.0)
        except Exception:
            mn = 0.0

        try:
            mx = float(self.max_rpm or 0.0)
        except Exception:
            mx = 0.0

        denom = mx - mn
        if denom <= 0:
            return 0.0

        p = (rpm - mn) / denom
        if p < 0.0:
            return 0.0
        if p > 1.0:
            return 1.0
        return p

    # Read-only progress property, auto-updates when rpm/min/max change
    p = AliasProperty(_get_p, None, bind=('rpm', 'min_rpm', 'max_rpm'))
