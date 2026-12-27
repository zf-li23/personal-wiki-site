# Leaf spring 2^(5-1) experiment (E = BCD): location and dispersion effects
spring <- data.frame(
  B = c(-1, 1, -1, 1, -1, 1, -1, 1, -1, 1, -1, 1, -1, 1, -1, 1),
  C = c(1, 1, -1, -1, 1, 1, -1, -1, 1, 1, -1, -1, 1, 1, -1, -1),
  D = c(1, 1, 1, 1, -1, -1, -1, -1, 1, 1, 1, 1, -1, -1, -1, -1),
  Q = rep(c(-1, 1), each = 8))
spring$E <- spring$B * spring$C * spring$D
heights <- matrix(c(7.78, 7.78, 7.81, 8.15, 8.18, 7.88, 7.50, 7.56, 7.50,
                    7.59, 7.56, 7.75, 7.94, 8.00, 7.88, 7.69, 8.09, 8.06,
                    7.56, 7.62, 7.44, 7.56, 7.81, 7.69, 7.50, 7.25, 7.12,
                    7.88, 7.88, 7.44, 7.50, 7.56, 7.50, 7.63, 7.75, 7.56,
                    7.32, 7.44, 7.44, 7.56, 7.69, 7.62, 7.18, 7.18, 7.25,
                    7.81, 7.50, 7.59), ncol = 3, byrow = TRUE)
spring$ybar <- rowMeans(heights)
spring$lns2 <- log(apply(heights, 1, var))

library(daewr)
par(mfrow = c(1, 2))
locmod <- lm(ybar ~ B * C * D * Q, spring)      # E appears as the B:C:D column
loc <- 2 * coef(locmod)[-1]
halfnorm(loc, labs = names(loc), alpha = 0.05)
dismod <- lm(lns2 ~ B * C * D * Q, spring)
dis <- 2 * coef(dismod)[-1]
halfnorm(dis, labs = names(dis), alpha = 0.3)
