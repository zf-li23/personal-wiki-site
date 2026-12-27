# Plasma etch 2^3 experiment: full and reduced models, interaction plot, contours.
etch <- expand.grid(A = c(-1, 1), B = c(-1, 1), C = c(-1, 1))
etch <- etch[rep(1:8, each = 2), ]
etch$rate <- c(550, 604, 669, 650, 633, 601, 642, 635,
               1037, 1052, 749, 868, 1075, 1063, 729, 860)
full <- lm(rate ~ A * B * C, data = etch)
reduced <- lm(rate ~ A * C, data = etch)
summary(full)
anova(reduced, full)

par(mfrow = c(1, 2))
interaction.plot(etch$A, etch$C, etch$rate, xlab = "A: gap (coded)",
                 ylab = "mean etch rate", trace.label = "C: power")
gap <- seq(0.8, 1.2, length.out = 101)
power <- seq(275, 325, length.out = 101)
yhat <- outer(gap, power, function(g, p)
  predict(reduced, data.frame(A = (g - 1) / 0.2, C = (p - 300) / 25)))
contour(gap, power, yhat, xlab = "gap (cm)", ylab = "power (W)",
        main = "Reduced model in natural units")
