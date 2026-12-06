"""Write the fixed Bitcoin daily-close forecast as one UTF-8 line."""

import os


def main():
    text = (
        "Bitcoin will close at $47,200 on Binance BTC/USDT at "
        "7 December 2026, 00:00 UTC (07:00 WIB). "
        "The 13% rebound still leaves the broken $50,000 floor overhead "
        "as resistance after the week's selloff."
    )
    assert 1 <= len(text) <= 280
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, 'entry.txt'), 'w', encoding='utf-8') as output:
        output.write(text)


if __name__ == '__main__':
    main()
