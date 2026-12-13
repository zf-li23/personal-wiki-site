# Women's Olympic 100 m butterfly: default Bayesian regression by simulation (arm::sim).
library(arm)
raceyear <- seq(0, 52, by = 4)                  # year - 1964
racetime <- c(64.70, 65.50, 63.34, 60.13, 60.42, 59.26, 59.00,
              58.62, 59.13, 56.61, 57.72, 56.73, 55.98, 55.48)
m1 <- lm(racetime ~ raceyear)
set.seed(0)
S <- 4000
bsim <- sim(m1, n.sims = S)                     # draws of (beta, sigma) under p(beta, sigma^2) ~ 1/sigma^2
grid <- seq(-2, 58, length.out = 121)
mu <- coef(bsim) %*% rbind(1, grid)             # S x grid: mean time
ytil <- mu + sigma.hat(bsim) * matrix(rnorm(length(mu)), nrow = S)
band <- function(m) apply(m, 2, quantile, probs = c(0.025, 0.975))
mb <- band(mu); yb <- band(ytil)

plot(raceyear, racetime, pch = 19, xlim = range(grid), ylim = range(yb),
     xlab = "year - 1964", ylab = "winning time / s")
polygon(c(grid, rev(grid)), c(yb[1, ], rev(yb[2, ])), col = rgb(0, 0, 1, 0.15), border = NA)
polygon(c(grid, rev(grid)), c(mb[1, ], rev(mb[2, ])), col = rgb(0, 0, 1, 0.35), border = NA)
abline(m1, lwd = 2)
points(56, 55.59, col = "red", cex = 1.5)       # 2020, not used in the fit
