# Normal probability plots of the effect estimates of two unreplicated fractional factorials
signs <- function(n, k) sapply(0:(k - 1), function(j) ifelse(bitwAnd(0:(n - 1), 2^j) > 0, 1, -1))

# Filtration rate, principal half fraction of the 2^4 with I = ABCD (D = ABC)
X <- signs(8, 3); A <- X[, 1]; B <- X[, 2]; C <- X[, 3]; D <- A * B * C
rate <- c(45, 100, 45, 65, 75, 60, 80, 96)
fit1 <- lm(rate ~ A + B + C + D + I(A * B) + I(A * C) + I(A * D))
eff1 <- 2 * coef(fit1)[-1]
names(eff1) <- c("A=BCD", "B=ACD", "C=ABD", "D=ABC", "AB=CD", "AC=BD", "AD=BC")

# Injection molding, 2^(6-2) with E = ABC, F = BCD
X <- signs(16, 4); A <- X[, 1]; B <- X[, 2]; C <- X[, 3]; D <- X[, 4]
E <- A * B * C; F <- B * C * D
shrinkage <- c(6, 10, 32, 60, 4, 15, 26, 60, 8, 12, 34, 60, 16, 5, 37, 52)
fit2 <- lm(shrinkage ~ A + B + C + D + E + F + I(A * B) + I(A * C) + I(A * D) +
             I(A * E) + I(A * F) + I(B * D) + I(B * F) + I(A * B * D) + I(A * C * D))
eff2 <- 2 * coef(fit2)[-1]
names(eff2) <- c("A", "B", "C", "D", "E", "F", "AB", "AC", "AD", "AE", "AF", "BD", "BF", "ABD", "ACD")

op <- par(mfrow = c(1, 2))
for (eff in list(eff1, eff2)) {
  res <- qqnorm(eff, datax = TRUE, xlab = "effect estimate", ylab = "normal quantile", main = "")
  big <- abs(eff) > 4
  text(res$x[big], res$y[big], names(eff)[big], pos = 4, cex = 0.8)
}
par(op)
