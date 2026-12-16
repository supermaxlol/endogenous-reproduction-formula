args <- commandArgs(trailingOnly = TRUE)
root <- if (length(args) >= 1) args[[1]] else getwd()
analysis_dir <- file.path(root, "results/validation/v1.7_threshold_range/analysis")
figure_dir <- file.path(root, "docs/submission_package/figures")
dir.create(figure_dir, recursive = TRUE, showWarnings = FALSE)

curve <- read.csv(file.path(analysis_dir, "threshold_curve.csv"))
band <- read.csv(file.path(analysis_dir, "band_summary.csv"))

curve$challenge_shock_interval <- as.integer(curve$challenge_shock_interval)
curve$initial_action_threshold <- as.numeric(curve$initial_action_threshold)
band$challenge_shock_interval <- as.integer(band$challenge_shock_interval)

intervals <- c(2L, 5L, 10L)
panel_titles <- c("Switching interval 2", "Switching interval 5", "Switching interval 10")

pdf(file.path(figure_dir, "RC001_Figure2_ThresholdRange.pdf"),
    width = 7.2, height = 3.3, useDingbats = FALSE)
par(mfrow = c(1, 3), mar = c(3.8, 3.6, 2.2, 0.9), mgp = c(2.2, 0.6, 0), las = 1,
    cex.axis = 0.95, cex.lab = 1.0, cex.main = 1.0, tcl = -0.25)

for (i in seq_along(intervals)) {
  interval <- intervals[[i]]
  panel <- curve[curve$challenge_shock_interval == interval, ]
  panel <- panel[order(panel$initial_action_threshold), ]
  row <- band[band$challenge_shock_interval == interval, ]

  plot(panel$initial_action_threshold, panel$success_rate,
       type = "n", ylim = c(0, 1.02), xlim = c(0.19, 0.81),
       xlab = "Fixed action threshold",
       ylab = if (i == 1) "Proportion successful" else "",
       main = panel_titles[[i]], bty = "l", col.axis = "#333333")
  grid(nx = NA, ny = NULL, col = "#EDEDED", lty = 1)

  rect(row$band95_low, -0.02, row$band95_high, 1.02,
       col = "#E8F0F8", border = NA)
  rect(row$full_success_band_low, -0.02, row$full_success_band_high, 1.02,
       col = "#C9DCEE", border = NA)
  abline(h = row$monitored_success, col = "#37824B", lty = 2, lwd = 1.4)
  abline(v = 0.38, col = "#666666", lty = 3, lwd = 1)

  lines(panel$initial_action_threshold, panel$success_rate,
        col = "#285F9E", lwd = 1.9)
  points(panel$initial_action_threshold, panel$success_rate,
         pch = 16, cex = 0.45, col = "#285F9E")

  if (i == 1) {
    legend("topright",
           legend = c("Fixed feedback", "Monitored at 0.38", "Selected 0.38"),
           col = c("#285F9E", "#37824B", "#666666"),
           lty = c(1, 2, 3), lwd = c(1.9, 1.4, 1), pch = c(16, NA, NA),
           pt.cex = 0.7, bty = "n", cex = 0.78)
  }
}

dev.off()
cat("wrote", file.path(figure_dir, "RC001_Figure2_ThresholdRange.pdf"), "\n")
