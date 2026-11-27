# Tamper test — the gate must fail on a wrong picture, and the exit code must say so

Run from an isolated copy of the slice (`cp -r` to a scratch disk), so the copy cannot lean on the checkout.
Each block is verbatim output; `gate exit=` is the gate s own status, captured before any pipe.

## 1. clean copy
```
candidate 0f34abba6ce1  control 5553554ed705  reproducible: both
RESULT: PASS (present, reproducible, depth-derived, contacts, comparison bound+meaningful)
gate exit=0
```

## 2. delivered PNG replaced by the control s PNG (the supervisor s tamper)
```
      ]
    }
  }
}
FAIL COMPARISON STALE for candidate: stored vs recomputed {'lap_front_x_cm': (-33.3, -31.7), 'lap_px': (9349, 105), 'lap_top_edge_angle_deg': (0.9, -1.3), 'lap_lowest_y_cm': (50.2, 50.9), 'png_sha256': ('5d0ae18ee288256ada486e9eb2a8b20168a8055566ea0ef0b783e8adb86f6d5a', '5b1a7ed9b4743ed97dfa3760e548046497f7ce5bbe96483a3301139cd8607f30')}
RESULT: FAIL (1 checks)
gate exit=1
```

## 3. delivered PNG replaced by a black image
```
FAIL COMPARISON STALE for candidate: stored vs recomputed {'has_lap_plane': (True, False), 'lap_front_x_cm': (-33.3, None), 'png_sha256': ('5d0ae18ee288256ada486e9eb2a8b20168a8055566ea0ef0b783e8adb86f6d5a', '7fc171d02932578a9e5c7e665625e24a719cfb4d38d3c809576eaa792dc0f457'), 'lap_top_edge_angle_deg': (0.9, None), 'lap_px': (9349, 0), 'seat_px': (1509, 0), 'seat_columns_cm': ([5.9, 20.0], []), 'lap_lowest_y_cm': (50.2, None)}
FAIL CANDIDATE has no lap plane in its own SVG
FAIL SEAT board barely visible (0 / 1509 px): the mass is not on the seat
FAIL KNEE claim has no image: the lap's front edge could not be located in the PNG
FAIL LAP underside None cm is not at the slab's floor (50.2 cm)
RESULT: FAIL (5 checks)
gate exit=1
```

## 4. delivered SVG replaced by the control s SVG
```
FAIL PATH COUNT 134 != report 137
FAIL COMPARISON STALE for candidate: stored vs recomputed {'lap_paths_in_svg': (5, 0), 'lap_px': (9349, 0), 'lap_fills_from_svg': (['#141b2a', '#223134', '#2c3b5c', '#4e6e75', '#a3bfc1'], []), 'curtain_fills_from_svg': ([], ['#223134', '#436067']), 'lap_lowest_y_cm': (50.2, None), 'curtain_px': (0, 34), 'lap_front_x_cm': (-33.3, None), 'svg_sha256': ('0f34abba6ce1a4c1b7abc2a4e5f6207599d5763d84f57cd649f345ef60b867ec', '5553554ed7054e0f6b0a4f2f144dff63085cb58f3322a6362ac5889c1bceb2be'), 'has_lap_plane': (True, False), 'lap_top_edge_angle_deg': (0.9, None)}
FAIL CANDIDATE has no lap plane in its own SVG
FAIL KNEE claim has no image: the lap's front edge could not be located in the PNG
FAIL LAP underside None cm is not at the slab's floor (50.2 cm)
RESULT: FAIL (6 checks)
gate exit=1
```
