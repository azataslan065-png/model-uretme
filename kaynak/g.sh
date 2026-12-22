cd ~/app; npx esbuild src/t3.js --bundle --format=iife --outfile=out/t3.bundle.js --log-level=error && node tools/gor.mjs "$@"
