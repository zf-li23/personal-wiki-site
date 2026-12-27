# Filtration rate 2^4 experiment: effects, normal and half-normal plots, Lenth's PSE.
plant <- expand.grid(A = c(-1, 1), B = c(-1, 1), C = c(-1, 1), D = c(-1, 1))
plant$rate <- c(45, 71, 48, 65, 68, 60, 80, 65, 43, 100, 45, 104, 75, 86, 70, 96)
model <- lm(rate ~ A * B * C * D, data = plant)
effects <- (coef(model) * 2)[-1]

par(mfrow = c(1, 2))
res <- qqnorm(effects, main = "Normal plot of effects")
text(res$x, res$y, labels = names(effects), pos = 3, cex = 0.6)
qqline(effects, col = 2)

m <- length(effects)
abs_eff <- sort(abs(effects))
q <- qnorm(0.5 + 0.5 * (seq_len(m) - 0.5) / m)
plot(q, abs_eff, xlab = "half-normal quantile", ylab = "|effect|",
     main = "Half-normal plot")
text(q, abs_eff, labels = names(abs_eff), pos = 2, cex = 0.6)
abline(0, median(abs(effects)) / 0.6745, col = 2)

# Lenth's method
s0 <- 1.5 * median(abs(effects))
pse <- 1.5 * median(abs(effects)[abs(effects) < 2.5 * s0])
ME <- qt(0.975, m / 3) * pse
SME <- qt(1 - (1 - 0.95^(1 / m)) / 2, m / 3) * pse
abline(h = c(ME, SME), lty = 2)
c(PSE = pse, ME = ME, SME = SME)
