args <- commandArgs(trailingOnly = TRUE)
root <- if (length(args) >= 1) args[[1]] else getwd()
analysis_dir <- file.path(root, "results/validation/v1.2_resource_stress/analysis")
figure_dir <- file.path(root, "docs/submission_package/figures")
dir.create(figure_dir, recursive = TRUE, showWarnings = FALSE)

cells <- read.csv(file.path(analysis_dir, "resource_heldout_cell_summary.csv"))
selected <- read.csv(file.path(analysis_dir, "resource_selected_thresholds.csv"))
cells$resource_supply_multiplier <- as.numeric(cells$resource_supply_multiplier)
cells$challenge_shock_interval <- as.integer(cells$challenge_shock_interval)
cells$initial_action_threshold <- as.numeric(cells$initial_action_threshold)
selected$resource_supply_multiplier <- as.numeric(selected$resource_supply_multiplier)
selected$challenge_shock_interval <- as.integer(selected$challenge_shock_interval)
selected$selected_fixed_threshold <- as.numeric(selected$selected_fixed_threshold)

modes <- c("fixed_feedback", "unchecked_meta", "recursive_meta")
labels <- c("Fixed feedback", "Error-driven updating", "Monitored updating")
colors <- c("#285F9E", "#D07812", "#37824B")
points <- c(16, 17, 15)
supplies <- c(0.70, 0.80, 0.90, 1.00)

draw_figure <- function() {
  layout(matrix(c(1, 2, 3, 3), nrow = 2, byrow = TRUE), heights = c(10, 1.2))
  for (interval in c(2, 5)) {
    par(mar = c(4.3, 4.4, 2.5, 0.8), cex = 0.9)
    plot(NA, xlim = c(0.68, 1.02), ylim = c(0, 1.05),
         xaxt = "n", xlab = "Supply level (share of nominal)", ylab = "Proportion successful",
         main = paste("Switching interval", interval), bty = "l")
    axis(1, at = supplies, labels = sprintf("%.2f", supplies))
    abline(h = seq(0, 1, by = 0.25), col = "#E7E7E7", lwd = 0.8)
    for (j in seq_along(modes)) {
      ys <- lows <- highs <- numeric(length(supplies))
      for (k in seq_along(supplies)) {
        multiplier <- supplies[[k]]
        threshold <- selected$selected_fixed_threshold[
          selected$resource_supply_multiplier == multiplier &
          selected$challenge_shock_interval == interval
        ]
        row <- cells[
          cells$resource_supply_multiplier == multiplier &
          cells$challenge_shock_interval == interval &
          cells$architecture_mode == modes[[j]] &
          cells$initial_action_threshold == threshold,
        ]
        if (nrow(row) != 1) stop("Could not resolve a unique held-out design cell")
        ys[[k]] <- row$maintenance_success_rate
        lows[[k]] <- row$maintenance_success_wilson_95_low
        highs[[k]] <- row$maintenance_success_wilson_95_high
      }
      lines(supplies, ys, col = colors[[j]], lwd = 1.8)
      points(supplies, ys, col = colors[[j]], pch = points[[j]], cex = 1.0)
      arrows(supplies, lows, supplies, highs, angle = 90, code = 3,
             length = 0.035, col = colors[[j]], lwd = 1.0)
    }
  }
  par(mar = c(0, 0, 0, 0), cex = 0.9)
  plot.new()
  legend("center", legend = labels, col = colors, lty = 1, lwd = 1.8,
         pch = points, bty = "n", cex = 0.9, horiz = TRUE)
}

pdf(file.path(figure_dir, "RC001_Figure1_SupplyStress.pdf"), width = 7.2, height = 4.4, onefile = TRUE)
draw_figure()
dev.off()

png(file.path(figure_dir, "RC001_Figure1_SupplyStress.png"), width = 2160, height = 1320, res = 300)
draw_figure()
dev.off()

cat("Saved figure files in", figure_dir, "\n")
