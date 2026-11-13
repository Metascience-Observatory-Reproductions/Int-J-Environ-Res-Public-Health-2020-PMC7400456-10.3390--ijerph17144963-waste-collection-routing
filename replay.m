% Regenerate Table 9 of Wu, Tao & Yang (2020), Int. J. Environ. Res. Public Health 17(14), 4963.
% Runs in MATLAB and in GNU Octave.
%
% MATLAB's default generator (a fresh session, or rng('default')) is the Mersenne Twister seeded
% with 5489. Octave has no rng('default'), so the same Mersenne Twister state is loaded from
% mt19937_seed5489_state.txt (624 state words plus the position word, as Octave expects); the first
% two draws are then 0.8147 and 0.9058, MATLAB's well-known first values.

if exist('OCTAVE_VERSION', 'builtin')
  rand('state', load('mt19937_seed5489_state.txt'));
else
  rng('default');
end
first = rand(1, 2);                  % check: 0.8147 0.9058 (counted among the 2710 earlier draws)
rand(2708, 1);                       % rest of the 2710 earlier draws, discarded
waste = 500 + 500*rand(30, 1);       % "Amount of Waste (kg)", points 1-30
rand(8398 - 2740, 1);                % 5658 draws, discarded
xy = 5*rand(32, 2);                  % column 1 = "X Coordinate", column 2 = "Y Coordinate" (32 slots)

% Published Table 9, rows Disposal Center, 1..30 (table9.csv), and the slot each row matches (1-based).
slot = [20, 1, 2, 3, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 4, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31];
X = [4.8, 0.98, 3.6, 3.35, 1.92, 2.46, 3.87, 0.74, 2.43, 0.36, 3.94, 1.97, 1.18, 0.4, 0.4, 4.64, 1.02, 4.78, 1.7, 0.3, 1.72, 3.02, 3.06, 2.78, 2.73, 1.01, 3.94, 1.74, 4.86, 0.58, 3.56];
Y = [4.74, 0.08, 1.05, 2.68, 4.27, 4.55, 1.67, 2.35, 0.01, 1.55, 2.43, 1.31, 3.42, 4.56, 2.85, 1.33, 4.64, 0.32, 3.13, 0.54, 2.58, 4.78, 1.36, 2.63, 3.56, 1.07, 4.13, 0.69, 2.19, 3.88, 3.52];
W = [626.87, 566.31, 772.5, 913.9, 918.5, 916.67, 601.86, 772.21, 937.47, 560.5, 928.18, 949.89, 608.93, 538.49, 737.11, 917.51, 734.7, 706.88, 751.37, 562.72, 566.14, 935.24, 801.48, 632.65, 932.4, 529.05, 728.88, 861.1, 669.5, 700.61];
unclaimedX = [21, 24, 29]; unclaimedY = [24, 29];   % published cells that do not equal the draw in their slot

gx = xy(slot, 1); gy = xy(slot, 2);
cx = true(31, 1); cx(1 + unclaimedX) = false;
cy = true(31, 1); cy(1 + unclaimedY) = false;
okx = round(100*gx) == round(100*X') & cx;
oky = round(100*gy) == round(100*Y') & cy;
okw = round(100*waste) == round(100*W');
fprintf('first draws: %.4f %.4f\n', first);
fprintf('X Coordinate: %d of %d claimed cells reproduced\n', nnz(okx), nnz(cx));
fprintf('Y Coordinate: %d of %d claimed cells reproduced\n', nnz(oky), nnz(cy));
fprintf('Amount of Waste (kg): %d of %d claimed cells reproduced\n', nnz(okw), numel(okw));
fprintf('unclaimed cells equal to the draw in their slot (should be 0): %d\n', ...
        nnz(round(100*gx(1 + unclaimedX)) == round(100*X(1 + unclaimedX)')) + nnz(round(100*gy(1 + unclaimedY)) == round(100*Y(1 + unclaimedY)')));
fprintf('\n%d of %d claimed cells reproduced in MATLAB/Octave.\n', nnz(okx) + nnz(oky) + nnz(okw), nnz(cx) + nnz(cy) + numel(okw));
